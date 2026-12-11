#!/usr/bin/env python3
"""Run the revised evidence policy with Qwen using the original local adapter."""

import argparse
import hashlib
import json
from pathlib import Path
import sys

import benchmark
import chatgpt_followup
import local_agent
import study
import trace_metrics


CONDITION = "evidence_policy"
# Keep the original standard instruction and append the exact revised wording.
INSTRUCTIONS = study.CONDITIONS["standard"] + "\n\n" + chatgpt_followup.POLICY


def totals(rows):
    """Include failure counts and task IDs at both overall and category levels."""
    functional_failed = sorted({row["task_id"] for row in rows if not row["functional_pass"]})
    evidence_failed = sorted({row["task_id"] for row in rows if not row["source_evidence"]})
    return {
        "runs": len(rows),
        "functional_passes": sum(row["functional_pass"] for row in rows),
        "functional_failures": sum(not row["functional_pass"] for row in rows),
        "functional_failed_tasks": functional_failed,
        "finished_and_passed": sum(row["status"] == "finished" and row["functional_pass"] for row in rows),
        "source_evidence": sum(row["source_evidence"] for row in rows),
        "source_evidence_failures": sum(not row["source_evidence"] for row in rows),
        "source_evidence_failed_tasks": evidence_failed,
        "questions": sum(row["question_count"] for row in rows),
        "provider_probes": sum(row["provider_probe_count"] for row in rows),
        "step_limits": sum(row["status"] == "step_limit" for row in rows),
    }


def analyze(group, results):
    rows = []
    for result in results:
        observed = trace_metrics.one_run(result, group)
        rows.append({**result, "source_evidence": observed["source_evidence"]})
    return {"overall": totals(rows), "by_category": {
        category: totals([row for row in rows if row["category"] == category])
        for category in ("act", "explore", "experiment", "ask")}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", required=True, help="New run folder; rerun same command to resume")
    parser.add_argument("--model", default="qwen3:14b")
    parser.add_argument("--url", default="http://127.0.0.1:11434")
    parser.add_argument("--max-steps", type=int, default=12)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--seed", type=int, default=598)
    parser.add_argument("--baseline", help="Original 72-run local-Qwen group")
    args = parser.parse_args()
    if args.max_steps < 1 or args.timeout < 1:
        parser.error("Limits must be positive")
    group = Path(args.group).resolve()
    # Keep historical groups on their recorded task set after adding fixtures.
    saved_manifest = json.loads((group / "manifest.json").read_text()) if group.exists() else None
    task_ids = ([entry[0] for entry in saved_manifest["runs"]] if saved_manifest else
                sorted(path.parent.name for path in benchmark.TASKS.glob("*/task.json")))
    manifest = {
        "model": args.model, "seed": args.seed, "max_steps": args.max_steps,
        "timeout": args.timeout, "condition": CONDITION,
        "standard_instruction": study.CONDITIONS["standard"],
        "revised_policy": chatgpt_followup.POLICY,
        "instruction_sha256": hashlib.sha256((INSTRUCTIONS + "\n").encode()).hexdigest(),
        "runs": [[task, CONDITION, 1] for task in task_ids],
    }
    if group.exists():
        if saved_manifest != manifest:
            parser.error("Existing group settings differ; choose a new folder")
    else:
        group.mkdir(parents=True)
        study.write_json(group / "manifest.json", manifest)
    study.CONDITIONS[CONDITION] = INSTRUCTIONS
    results_path = group / "agent_results.json"
    results = json.loads(results_path.read_text()) if results_path.exists() else []
    completed = {(row["task_id"], row["condition"], row["trial"]) for row in results}
    if len(completed) != len(results):
        parser.error("Duplicate completed run identities")
    for index, task_id in enumerate(task_ids, 1):
        key = (task_id, CONDITION, 1)
        if key in completed:
            continue
        if (group / f"{task_id}-{CONDITION}-t1").exists():
            parser.error(f"Incomplete run {task_id}; inspect before resuming")
        print(f"[{index}/{len(task_ids)}] {task_id} {CONDITION}", flush=True)
        result = local_agent.run_one(args, task_id, CONDITION, 1, group)
        results.append(result)
        study.write_json(results_path, results)
        print(f"  {result['status']} pass={result['functional_pass']} questions={result['question_count']} probes={result['provider_probe_count']}", flush=True)
    revised = analyze(group, results)
    summary = {"model": args.model, "condition": CONDITION, "complete": len(results) == len(task_ids),
               "planned_runs": len(task_ids), "completed_runs": len(results), **revised,
               "note": "Development fixtures; one local-model trial per task. Source evidence is automated, not manual decision accuracy. See manifest for the task set."}
    if args.baseline:
        baseline_group = Path(args.baseline).resolve()
        original = json.loads((baseline_group / "agent_results.json").read_text())
        baseline_model = json.loads((baseline_group / "manifest.json").read_text())["model"]
        if baseline_model != args.model:
            parser.error("Baseline model does not match revised model")
        summary["comparison"] = {condition: analyze(baseline_group, [row for row in original if row["condition"] == condition])
                                 for condition in ("standard", "ask_when_unsure", "decision_policy")}
    study.write_json(group / "summary.json", summary)
    print(json.dumps({"complete": summary["complete"], "revised": summary["overall"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
