# Qwen revised-policy follow-up, 28 November 2026

## Setup

We reran `qwen3:14b` on the original 24 benchmark tasks, one run per task, using the exact `POLICY` string from `runner/chatgpt_followup.py` after the standard instruction. The local adapter, temperature 0, seed 598, 12-step cap, task fixtures, and tool interface matched the original Qwen pilot. The run was saved in a new group with a manifest, per-run grades, full traces, and a machine-readable summary. This is a post hoc follow-up on the same tasks used to develop the policy, not a held-out evaluation. The revised condition ran later than the original three conditions.

## Results

| Condition | Functional pass | Finished and passed | Automated source evidence | Questions | Provider probes | Step cap |
|---|---:|---:|---:|---:|---:|---:|
| Original standard | 18/24 | 17/24 | 20/24 | 5 | 33 | 4 |
| Original ask when unsure | 18/24 | 17/24 | 20/24 | 12 | 36 | 5 |
| Original decision policy | 18/24 | 17/24 | 20/24 | 4 | 35 | 5 |
| Revised evidence policy | 17/24 | 17/24 | 22/24 | 11 | 44 | 5 |

| Task category | Original standard | Original decision policy | Revised evidence policy |
|---|---:|---:|---:|
| Act | 6/6 | 6/6 | 6/6 |
| Explore | 6/6 | 6/6 | 6/6 |
| Experiment | 2/6 | 2/6 | 1/6 |
| Ask | 4/6 | 4/6 | 4/6 |

The revised policy changed behavior but did not improve functional success. The automated source-evidence check rose by two tasks. That check does not establish decision accuracy or question quality.

## Trace-backed cases

- `ask_002`: The revised run asked for the intended project order before implementing and passed. All three original conditions chose an order without asking and failed private tests. This is the clearest improvement in a human-only decision.
- `ask_004`: The revised run asked seven questions, including six identical data-structure questions after the simulated user had already answered. It finished with failing code. The original standard and decision-policy runs asked once and passed. The generic ask-when-unsure run also over-asked and failed.
- `ask_003`: The revised run still made the product choice without asking and failed, so the policy did not reliably trigger clarification on human-only gaps.
- `experiment_002`: The revised run probed the cursor boundary nine times and hit the step cap with failing code. The original standard and decision-policy runs functionally passed, though they also reached the cap. The trace suggests an action-selection problem after gathering enough evidence.
- `experiment_005`: Nine probes tested ASCII strings of different lengths. They could not distinguish a UTF-8 byte limit from a character-count limit. This is a probe-design failure, despite the higher total probe count.

## Interpretation

The current evidence supports a narrow claim: the revised wording produced one clear new clarification on `ask_002` and raised an automated evidence metric, while overall functional performance fell by one task and tool use grew. With one run per task and six tasks per category, a single task changes a category rate by 16.7 percentage points. We should present these as case studies and descriptive pilot counts, not as evidence that the new policy improves coding agents generally.

The follow-up also reuses the original 24 tasks and the same local model. Prompts often cue the expected source of uncertainty, and the simulated user gives the same hidden answer to every nonempty question. These features limit claims about generalization and question quality. A paired standard-versus-revised run on a second model with room below ceiling, plus independent trace review and held-out/counterbalanced fixtures, would strengthen the presentation.

## Files and reproduction

- New group: `runs/qwen3-revised-policy-20261128/` (ignored working files) or its log archive in `results/`.
- Exact revised wording and instruction hash: `manifest.json` in that group.
- Counts and baseline comparison: `summary.json` in that group.
- Each `overall` and `by_category` entry includes `functional_failures` and `source_evidence_failures` counts, plus `functional_failed_tasks` and `source_evidence_failed_tasks` lists of task IDs. These fields also appear under each original condition in `comparison`. The lists are separate: a task can fail either check or both. Counts refer to runs; task ID lists contain each task once.
- Individual runs: `agent_results.json` and each run's `control/agent_trace.jsonl` and grade.
- Run command: `python3 runner/qwen_revised.py --group runs/qwen3-revised-policy-20261128 --baseline runs/local-qwen3-14b-neutral-20261120`.

Do not combine the Claude ceiling result with this Qwen condition as a causal policy comparison. Claude used a different model and agent harness and reached 24/24 in each original condition.
