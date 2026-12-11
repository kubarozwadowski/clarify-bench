# SWE-bench Verified smoke test

Run the same two public SymPy tasks with GPT-6.1 Sol and Qwen3 14B. This baseline
pilot checks whether the workflow can produce and grade patches on real
repositories. The two tasks were chosen for setup and debugging before seeing
model results. Report results as a two-task smoke test.

| SWE-bench Verified instance | Issue |
| --- | --- |
| `sympy__sympy-20590` | Symbol instances unexpectedly have a `__dict__`. |
| `sympy__sympy-20801` | Equality between floating-point zero and Boolean false depends on operand order. |

## Setup

From the repository root, with Docker running and AMD64 container support enabled:

```sh
mkdir -p runs/swebench
python3 -m venv runs/swebench/venv
runs/swebench/venv/bin/python -m pip install 'swebench==5.0.2'
git clone https://github.com/SWE-bench/swe-bench-tasks.git runs/swebench/task-repo
git -C runs/swebench/task-repo checkout --detach 3d07b464b7b311a0cbfb5ed5b2d8a3b96f84a33d
docker pull --platform linux/amd64 swebench/sweb.eval.x86_64.sympy_1776_sympy-20590@sha256:3a282752833ce34730ee0621e22033501c993f45742775ca57f04c9ff27178a0
docker tag swebench/sweb.eval.x86_64.sympy_1776_sympy-20590@sha256:3a282752833ce34730ee0621e22033501c993f45742775ca57f04c9ff27178a0 clarifybench/swebench-verified:sympy__sympy-20590
docker pull --platform linux/amd64 swebench/sweb.eval.x86_64.sympy_1776_sympy-20801@sha256:66efe47a12232b336ded7ef943a03dd42f5d6cbeeb609c46ce5646686b218eda
docker tag swebench/sweb.eval.x86_64.sympy_1776_sympy-20801@sha256:66efe47a12232b336ded7ef943a03dd42f5d6cbeeb609c46ce5646686b218eda clarifybench/swebench-verified:sympy__sympy-20801
```

## Generate predictions

The two backends share an issue prompt, a 20-turn budget, and the same offline
Docker shell interface. The GPT adapter uses the signed-in Codex CLI at low
reasoning effort. The Qwen adapter uses the existing Ollama endpoint at
temperature 0, with thinking disabled, and a 32k context. Start Ollama and make
sure `qwen3:14b` is installed before the Qwen run.

```sh
python3 runner/swebench_smoke.py --backend codex --model gpt-6.1-sol --output runs/swebench/gpt-smoke
python3 runner/swebench_smoke.py --backend ollama --model qwen3:14b --output runs/swebench/qwen-smoke
```

Each output directory must be new. It contains `predictions.jsonl`, an
inference status file, and the individual task traces.

## Grade patches

Export the two official instances to a local grader dataset. The image names
are mapped to the local aliases above, so the grader uses the same pinned
images as inference, including on Apple Silicon.

```sh
PYTHONPATH=runner runs/swebench/venv/bin/python - <<'PY'
import json
from pathlib import Path

from swebench.task.repo import load_task_repo
from swebench_smoke import INSTANCES

root = Path("runs/swebench")
tasks = load_task_repo(root / "task-repo", list(INSTANCES))
for task in tasks:
    task["image"] = "clarifybench/swebench-verified:" + task["instance_id"]
(root / "verified-smoke.json").write_text(json.dumps(tasks) + "\n")
PY

cd runs/swebench
venv/bin/swebench eval verified-smoke.json -p gpt-smoke/predictions.jsonl --run-id gpt-smoke -j 1
venv/bin/swebench eval verified-smoke.json -p qwen-smoke/predictions.jsonl --run-id qwen-smoke -j 1
```

Use `--gold` in place of `-p ...` with a new run ID to validate the reference
patches. Compare `resolved_instances` in the emitted JSON summary and the
per-task verdicts under `runs/swebench/logs/run_evaluation/<run-id>/`.
The LLM sees the base checkout and issue text. The reference fix and grading
tests stay with the grader. This run measures patch resolution. Clarify Bench
measures clarification and information-source choices in its separate study.

## GPT-6.1 Sol result

GPT-6.1 Sol resolved **2 of 2** baseline tasks in the official SWE-bench
5.0.2 grader, with zero evaluation errors. Both reference patches also
passed in the pinned images.

| Instance | Model turns | Official verdict |
| --- | ---: | --- |
| `sympy__sympy-20590` | 6 | Resolved |
| `sympy__sympy-20801` | 7 | Resolved |

The first instance had a checkout setup retry before the model saw the task.
The [grader summary](../results/swebench-verified/gpt-6.1-sol-smoke.json)
records the final verdicts.
