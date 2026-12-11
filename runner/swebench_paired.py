"""Prepare and run the fixed 20-task SWE-bench Verified comparison."""

import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import json
from pathlib import Path
import subprocess
from time import monotonic, sleep
from types import SimpleNamespace

from local_agent import emit_event
from study import CONDITIONS, write_json
from swebench_smoke import docker, model_relay, run_task


BASELINE = "standard"
POLICY = "decision_policy"
PROTOCOL = Path(__file__).resolve().parents[1] / "benchmarks" / "swebench-verified-20.json"
FIXTURE_SETUP = CONDITIONS[BASELINE].removesuffix("Make the requested change and report what you did.")
TOOL_CONTEXT = (
    "The issue text below is the task request and /testbed is the project. "
    "The only available tool is the shell. You can run local experiments. "
    "There is no simulated user or provider tool in this benchmark. If a detail "
    "remains unresolved after checking available evidence, state your assumption."
)


def prepare_group(args):
    from swebench.task.repo import load_task_repo

    root = args.group
    protocol = json.loads(PROTOCOL.read_text())
    revision = subprocess.check_output(
        ["git", "-C", args.task_repo, "rev-parse", "HEAD"], text=True
    ).strip()
    if revision != protocol["task_repo_commit"]:
        raise ValueError(f"Check out task repo commit {protocol['task_repo_commit']}")
    scheduled = {task["instance_id"]: task for task in protocol["tasks"]}
    dataset = load_task_repo(args.task_repo, list(scheduled))
    for task in dataset:
        if task["split"] != "test" or "SWE-bench/SWE-bench_Verified" not in task["datasets"]:
            raise ValueError(f"Expected a Verified test instance: {task['instance_id']}")

    model = args.model or ("qwen3:14b" if args.backend == "ollama" else "gpt-6.1-sol")
    manifest = {**protocol, "backend": args.backend, "model": model,
                "effort": "low", "ollama_url": args.ollama_url}
    (root / "images").mkdir(parents=True, exist_ok=True)
    manifest_path = root / "manifest.json"
    if manifest_path.exists() and json.loads(manifest_path.read_text()) != manifest:
        raise ValueError("Use a new group for different model settings")
    write_json(manifest_path, manifest)

    def prepare_image(task):
        instance = task["instance_id"]
        image = scheduled[instance]
        if task["image"].removesuffix(":latest") != image["image_ref"].split("@", 1)[0]:
            raise ValueError(f"Official image name changed for {instance}")
        if docker("image", "inspect", image["image_ref"], check=False).returncode:
            docker("pull", "--platform=linux/amd64", image["image_ref"], timeout=600)
        image_id = docker("image", "inspect", "--format", "{{.Id}}", image["image_ref"]).stdout.strip()
        if image_id != image["image_id"]:
            raise ValueError(f"Image ID mismatch for {instance}")
        alias = f"clarifybench/swebench-verified-paired:{instance}"
        docker("tag", image_id, alias)
        write_json(root / "images" / f"{instance}.json", {"image": alias, "id": image_id})
        task["image"] = alias
        print(f"{instance}: image ready", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(prepare_image, dataset))
    write_json(root / "verified-sympy-20.json", dataset)
    (root / "images" / "complete").touch()


def run_pair(root, task_repo, manifest, task, get_reply):
    task_id = task["instance_id"]
    image = json.loads((root / "images" / f"{task_id}.json").read_text())["id"]
    for condition in task["order"]:
        output = root / condition
        result_file = output / f"{task_id}.json"
        if result_file.exists():
            continue
        args = SimpleNamespace(task_repo=task_repo, model=manifest["model"],
                               output=output, max_steps=manifest["max_steps"])
        instructions = TOOL_CONTEXT + "\n\n" + CONDITIONS[condition].removeprefix(FIXTURE_SETUP)
        print(f"{task_id} [{condition}]: starting", flush=True)
        started = monotonic()
        try:
            status, patch = run_task(args, task_id, get_reply, image=image, instructions=instructions)
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            status, patch = "error", ""
            emit_event(output / f"{task_id}.jsonl", {"type": "error", "error": str(exc)})
            print(f"{task_id} [{condition}]: {exc}", flush=True)
        write_json(result_file, {
            "status": status, "seconds": round(monotonic() - started, 2),
            "prediction": {"instance_id": task_id, "model_name_or_path": manifest["model"],
                           "model_patch": patch},
        })
        print(f"{task_id} [{condition}]: {status}, patch bytes={len(patch.encode())}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", type=Path, required=True)
    parser.add_argument("--task-repo", type=Path, default=Path("runs/swebench/task-repo"))
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--backend", choices=("codex", "ollama"), default="ollama")
    parser.add_argument("--model")
    parser.add_argument("--ollama-url", default="http://localhost:11434")
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("--workers must be positive")
    root = args.group
    docker("info", "--format", "{{.ServerVersion}}")
    if args.prepare:
        prepare_group(args)
        return
    manifest = json.loads((root / "manifest.json").read_text())
    get_reply = model_relay(manifest.get("backend", "codex"), manifest["model"],
                            manifest["effort"], manifest.get("ollama_url", "http://localhost:11434"))
    for condition in (BASELINE, POLICY):
        (root / condition).mkdir(exist_ok=True)
    pending = list(manifest["tasks"])
    active = set()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        while pending or active:
            ready = [task for task in pending
                     if (root / "images" / (task["instance_id"] + ".json")).is_file()]
            for task in ready[:args.workers - len(active)]:
                pending.remove(task)
                active.add(pool.submit(run_pair, root, args.task_repo, manifest, task, get_reply))
            if active:
                done, active = wait(active, timeout=2, return_when=FIRST_COMPLETED)
                for future in done:
                    future.result()
            elif pending and (root / "images" / "complete").exists():
                missing = ", ".join(task["instance_id"] for task in pending)
                raise ValueError(f"Images unavailable after preparation: {missing}")
            elif pending:
                sleep(2)

    for condition in (BASELINE, POLICY):
        folder = root / condition
        records = [(folder / (task["instance_id"] + ".json")).read_text()
                   for task in manifest["tasks"] if condition in task["order"]]
        if not records:
            continue
        predictions = [json.loads(record)["prediction"] for record in records]
        (folder / "predictions.jsonl").write_text(
            "".join(json.dumps(prediction) + "\n" for prediction in predictions)
        )


if __name__ == "__main__":
    main()
