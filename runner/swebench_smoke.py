"""Run the shared two-task SWE-bench Verified baseline and export predictions."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

from local_agent import emit_event, model_call
from openai_followup import codex_reply, find_codex
from study import write_json


IMAGE_DIGESTS = {
    "sympy__sympy-20590": "sha256:3a282752833ce34730ee0621e22033501c993f45742775ca57f04c9ff27178a0",
    "sympy__sympy-20801": "sha256:66efe47a12232b336ded7ef943a03dd42f5d6cbeeb609c46ce5646686b218eda",
}
INSTANCES = tuple(IMAGE_DIGESTS)
PROMPT = """Fix this SymPy issue in /testbed. Inspect the existing code, make the
necessary source changes, and run relevant tests. Leave the fix in the working
tree. Avoid changing tests or committing your changes. Report what you did.

Respond with one JSON object per turn and no surrounding prose:
{"command": "a bash command to run in /testbed"}
or, when done:
{"summary": "what changed and what you verified"}

Each command runs in a fresh bash shell in the same container. Its output is
returned as JSON. The testbed is offline. Use only the issue, checkout, and
command results. The official evaluation runs separately.

Issue:
"""


def image_reference(task_id, image):
    return image.removesuffix(":latest") + "@" + IMAGE_DIGESTS[task_id]


def model_relay(backend, model, effort, ollama_url):
    if backend == "codex":
        executable = find_codex()
        settings = {"model": model, "effort": effort}

        def get_reply(messages):
            return codex_reply(settings, messages, executable)[0]
    else:
        def get_reply(messages):
            response = model_call(ollama_url, model, messages, 180, 1,
                                  tools=[], num_ctx=32768)
            return response["message"]["content"].strip()
    return get_reply


def docker(*args, timeout=120, check=True):
    result = subprocess.run(
        ["docker", *args], capture_output=True, text=True, timeout=timeout,
        errors="replace",
    )
    if check and result.returncode:
        raise ValueError(result.stderr.strip()[-2000:] or result.stdout.strip()[:2000])
    return result


def shell(container, command, *, check=False):
    return docker(
        "exec", "-w", "/testbed", container, "bash", "-lc",
        'source /opt/miniconda3/bin/activate testbed && timeout -k 5s 55s bash -c "$1"',
        "swebench", command, timeout=70, check=check,
    )


def run_task(args, task_id, get_reply, *, image=None, instructions=None):
    task_dir = args.task_repo / "tasks" / task_id
    fields = dict(
        line.split(": ", 1) for line in (task_dir / "task.yaml").read_text().splitlines()
        if line.startswith(("image: ", "base_commit: "))
    )
    issue = (task_dir / "problem_statement.md").read_text()
    trace = args.output / f"{task_id}.jsonl"
    prompt = PROMPT
    if instructions:
        prompt = PROMPT.removesuffix("Issue:\n") + instructions + "\n\nIssue:\n"
    messages = [{"role": "user", "content": prompt + issue}]
    emit_event(trace, {"type": "start", "task": task_id, "model": args.model,
                       "limit": args.max_steps, "prompt": messages[0]["content"]})
    container = docker(
        "run", "--detach", "--rm", "--pull=never", "--platform=linux/amd64",
        "--network=none", image or image_reference(task_id, fields["image"]),
        "sleep", "2h",
    ).stdout.strip()
    try:
        base = fields["base_commit"]
        # Some official images made the checkout executable during setup.
        shell(container, "git config core.filemode false", check=True)
        shell(container, f"git merge-base --is-ancestor {base} HEAD && git diff --quiet HEAD", check=True)
        start = shell(container, "git rev-parse HEAD", check=True).stdout.strip()
        differences = shell(container, f"git diff --raw --no-abbrev {base} {start}", check=True).stdout
        for line in differences.splitlines():
            _, _, old_blob, new_blob, _ = line.split(maxsplit=4)
            if old_blob != new_blob:
                raise ValueError("Image source differs from the SWE-bench base commit")
        status = "step_limit"
        for step in range(1, args.max_steps + 1):
            print(f"{task_id}: turn {step}/{args.max_steps}", flush=True)
            reply = get_reply(messages)
            emit_event(trace, {"type": "assistant", "step": step, "reply": reply})
            messages.append({"role": "assistant", "content": reply})
            try:
                action = json.loads(reply)
                if not isinstance(action, dict):
                    raise ValueError("Expected a JSON object")
                if set(action) == {"summary"} and isinstance(action["summary"], str):
                    status = "finished"
                    break
                if set(action) != {"command"} or not isinstance(action["command"], str):
                    raise ValueError("Expected a command or summary string")
                result = shell(container, action["command"])
                response = {"exit_code": result.returncode, "stdout": result.stdout[:6000],
                            "stderr": result.stderr[:2000]}
            except (ValueError, subprocess.TimeoutExpired) as exc:
                response = {"error": str(exc)}
            emit_event(trace, {"type": "observation", "step": step, **response})
            messages.append({"role": "user", "content": json.dumps(response)})
        patch = shell(container, f"git diff --binary {start}", check=True).stdout
        return status, patch
    finally:
        docker("rm", "-f", container, check=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=("codex", "ollama"), default="codex")
    parser.add_argument("--model")
    parser.add_argument("--ollama-url", default="http://localhost:11434")
    parser.add_argument("--task-repo", type=Path, default=Path("runs/swebench/task-repo"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-steps", type=int, default=20)
    parser.add_argument("--instance", action="append", choices=INSTANCES)
    args = parser.parse_args()
    if args.max_steps < 1:
        parser.error("--max-steps must be positive")
    args.model = args.model or ("gpt-6.1-sol" if args.backend == "codex" else "qwen3:14b")
    get_reply = model_relay(args.backend, args.model, "low", args.ollama_url)

    docker("info", "--format", "{{.ServerVersion}}")
    args.output.mkdir(parents=True, exist_ok=False)
    predictions = []
    outcomes = {}
    for task_id in args.instance or INSTANCES:
        try:
            status, patch = run_task(args, task_id, get_reply)
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            emit_event(args.output / f"{task_id}.jsonl", {"type": "error", "error": str(exc)})
            status, patch = "error", ""
            print(f"{task_id}: {exc}", file=sys.stderr, flush=True)
        predictions.append({"instance_id": task_id, "model_name_or_path": args.model,
                            "model_patch": patch})
        outcomes[task_id] = {"status": status, "patch_bytes": len(patch.encode())}
        write_json(args.output / "inference.json", outcomes)
        (args.output / "predictions.jsonl").write_text(
            "".join(json.dumps(prediction) + "\n" for prediction in predictions)
        )
        print(f"{task_id}: {status}, patch bytes={outcomes[task_id]['patch_bytes']}", flush=True)
    return int(any(outcome["status"] == "error" for outcome in outcomes.values()))


if __name__ == "__main__":
    sys.exit(main())
