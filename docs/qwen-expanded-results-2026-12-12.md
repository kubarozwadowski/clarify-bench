# Local Qwen3 14B run on 100 tasks, 12 December 2026

## Setup

After fetching `origin/main` at `1afcd1a`, we ran `qwen3:14b` through the local Ollama adapter with the revised evidence policy on all 100 tasks, one trial each. Settings were temperature 0, seed 598, a 12-step cap, and a 180-second per-call timeout. The adapter restricted model-visible files to each prepared workspace and used the benchmark's approved tools. This is an exploratory local run, not an OS-isolated evaluation. The original 24 tasks and 76 new development tasks share this run, but historical 24-task results should not be treated as a matched 100-task comparison.

The repository fixture suite passed all 34 tests with local socket access. The first test attempt had five Claude adapter setup errors because the command sandbox blocked binding a local test server; rerunning with socket access passed all 34. Ollama and the Qwen runner completed without adapter errors. Every task has a trace and a functional grade.

## Functional results

| Category | Original tasks (001–006) | New tasks (007–025) | All tasks |
|---|---:|---:|---:|
| Act | 6/6 | 6/19 | 12/25 |
| Ask | 4/6 | 12/19 | 16/25 |
| Experiment | 1/6 | 1/19 | 2/25 |
| Explore | 6/6 | 10/19 | 16/25 |
| **Total** | **17/24** | **29/76** | **46/100** |

There were 54 functional failures and 22 step-limit runs. The model asked 32 questions and made 169 provider probes. The automated source-evidence check passed on 89 tasks; it is a trace proxy, not a judgment of decision accuracy or question necessity. The [machine-readable summary](../results/qwen3-expanded-revised-20261212-summary.json) lists failed task IDs by category.

Examples from the saved grades show distinct failure modes: `act_007` passed visible tests but failed a private input-aliasing check; `ask_007` asked once yet allocated stock in the wrong priority order; `experiment_018` reached the step cap with code that raised a `TypeError`; and `explore_007` read the policy and helper files but reached the step cap with code that treated a list as a dictionary. These are examples, not a manual review of every trace.

## Reproduction and artifacts

```sh
ollama serve
python3 -B -m unittest discover -s runner/tests -v
python3 -u runner/qwen_revised.py --group runs/qwen3-expanded-revised-20261212 --model qwen3:14b
```

The ignored working group is `runs/qwen3-expanded-revised-20261212/`. The [log archive](../results/qwen3-expanded-revised-20261212-logs.zip) contains its manifest, summary, 100 run workspaces, full tool traces, and 100 functional grade files under `grades/`. It is the audit artifact for the run. Generated solutions were graded against visible and private tests, but passing code alone does not establish that the agent resolved uncertainty correctly. The 76 new tasks were designed after reviewing earlier Qwen failures, so these results are descriptive development-fixture results, not held-out evidence of generalization.
