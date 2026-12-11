# SWE-bench Verified paired comparison

The [fixed study manifest](../benchmarks/swebench-verified-20.json) lists the
same 20 SymPy tasks, condition order for each task, and official Docker image
digests for both models. The tasks were sampled with seed 598 from the SymPy
Verified test cases after excluding the two earlier smoke tasks. Each condition
runs first on 10 tasks. Both use the same shell interface, a fresh offline
container, and a 20-turn limit.

The baseline asks the agent to make the change and report what it did. The
original policy adds the decision rules from `runner/study.py`. Both prompts
explain that SWE-bench provides local experiments through the shell and has
no simulated user or external provider tool.

## Run Qwen3 14B

From the repository root, start Docker and Ollama. Enable AMD64 container
support on Apple Silicon. Install the exact Ollama tag with
`ollama pull qwen3:14b` if it is missing.

```sh
mkdir -p runs/swebench
python3 -m venv runs/swebench/venv
runs/swebench/venv/bin/python -m pip install 'swebench==5.0.2'
git clone https://github.com/SWE-bench/swe-bench-tasks.git runs/swebench/task-repo
git -C runs/swebench/task-repo checkout --detach 3d07b464b7b311a0cbfb5ed5b2d8a3b96f84a33d

runs/swebench/venv/bin/python runner/swebench_paired.py \
  --prepare --backend ollama --model qwen3:14b --workers 4 \
  --group runs/swebench/qwen-paired-20

python3 runner/swebench_paired.py --workers 1 --group runs/swebench/qwen-paired-20
```

If the task repo is already cloned, use the checkout command on that copy.
Preparation pulls the pinned images and exports the official grader inputs
under the run directory. The run reads the model settings saved during
preparation. Qwen uses temperature 0, seed 1, thinking disabled, and a 32k
context. Running the same command again resumes the group and retains existing
run records.

## Grade the two conditions

```sh
cd runs/swebench/qwen-paired-20
../venv/bin/swebench eval verified-sympy-20.json -p standard/predictions.jsonl --run-id standard -j 2
../venv/bin/swebench eval verified-sympy-20.json -p decision_policy/predictions.jsonl --run-id decision_policy -j 2
```

Compare `resolved_instances` in the two emitted JSON summaries. Compare
`resolved_ids` to see whether the prompts solved the same tasks. A model
timeout is recorded in the per-task inference output and can appear as an
empty prediction in the grader report. Use `--gold` with a fresh run ID if
you want to validate the reference patches on your machine.

## GPT-6.1 Sol result

| Metric | Baseline | Original policy |
| --- | ---: | ---: |
| Resolved across all 20 tasks | 14/20 | 13/20 |
| Resolved on the 19 completed pairs | 13/19 | 13/19 |
| Median model turns on completed pairs | 8 | 9 |

Both conditions solved the same 13 of the 19 completed pairs. On
`sympy__sympy-13551`, the baseline passed and the policy run hit a model
response timeout before submitting a patch. All 20 reference patches passed.
The [compact comparison](../results/swebench-verified/paired-20/gpt-6.1-sol-comparison.json)
includes per-task outcomes. The official grader summaries are in the same
directory. Large run artifacts are kept under the ignored `runs/` directory.
