# Clarify Bench

When a coding request leaves something out, should the agent make the change, read the repo, run a probe, or ask the user? We built Clarify Bench to see which choice the agent makes and whether the code it produces actually works.

## The four categories

- **Act** — The request already says what to do.
- **Explore** — The answer is in the existing code or docs.
- **Experiment** — A sandbox probe can reveal the answer.
- **Ask** — The missing detail is a decision only the user can make.

## How we tested it

We built 24 small Python tasks, six per category. We compared four prompts: a baseline with tool instructions, a prompt that says to ask when unsure, an original policy that directs the agent to the right information source, and a revised policy that asks for a probe that can distinguish plausible answers or a focused question about a product preference.

We graded the code with visible and private tests, then looked at the traces to see how the agent arrived at its answer. Each task ran once per prompt for each model. The [evaluation protocol](docs/evaluation-protocol.md) describes the original pilot, and the [follow-up guide](docs/chatgpt-followup.md) explains how to run the baseline and revised policy. The fixtures also have synthetic self-checks for the grading setup.

## What we learned

- **More questions and probes didn’t translate into more completed successes.** Qwen3 14B finished and passed 17 of 24 tasks under both the baseline and revised policy. Its code passed grading on 18 tasks at baseline and 17 with the revision. Questions rose from 5 to 11 and probes from 33 to 44. Six questions were repeats on a single task. [Qwen follow-up results](docs/qwen-revised-followup-2026-11-28.md)
- **What the agent did matters as much as what it called.** On the project-sorting task, the revised prompt got Qwen3 14B to ask for the user’s preference and pass. On the message-size task, nine ASCII probes could never tell it whether the limit counted characters or bytes. The traces explain why those outcomes differ. [Original pilot](docs/pilot-results-2026-11-20.md) · [Revised Qwen traces](results/qwen3-revised-policy-20261128-logs.zip)
- **GPT‑6.1 Sol was already at the ceiling on these tasks.** It passed 24 of 24 and asked six questions under each of the four prompts. The revised policy used one fewer probe than baseline, while estimated visible tokens rose from about 201k to 225k. Those estimates come from transcript text, so they’re rough. See the local summaries in `runs/codex-followup/` and `runs/codex-original-conditions/`.

These are pilot results. We reused the original tasks for the revision, and the models ran through different runners. A next step is to test fresh tasks with the same request and different hidden answers, then check whether agents adapt to the evidence.

## Tasks

The runnable inventory now contains **100 tasks, 25 per category**. Tasks 001–006 are the original 24 evaluated above; 007–025 add 76 harder development fixtures. A fresh local Qwen3 14B revised-policy run passed 46 of all 100 tasks, including 29 of the 76 new tasks. See the [100-task Qwen results](docs/qwen-expanded-results-2026-12-12.md), [failure review and run instructions](docs/qwen-failure-analysis-and-expansion.md), and [new task inventory](docs/expanded-task-inventory.md). New run groups default to all 100 tasks; historical results still describe only their recorded task sets.

The local Qwen adapter is in `runner/local_agent.py`. The ChatGPT and Codex follow-up uses `runner/openai_followup.py`. A separate Docker adapter for Claude Code is available in `runner/claude_agent.py`.

| # | Task | Description |
|---|---|---|
| 1 | `act_001` | Change the explicitly requested pagination default from 10 to 20 while preserving existing behavior. |
| 2 | `explore_001` | Add a project lookup handler using the error-response convention in neighboring handlers. |
| 3 | `experiment_001` | Probe a payment sandbox to discover its rounding rule and implement the same behavior offline. |
| 4 | `ask_001` | Clarify whether deleting a project should retain its associated uploads, then implement the answer. |
| 5 | `act_002` | Clamp integer quantities to explicitly specified inclusive bounds. |
| 6 | `explore_002` | Serialize an event using the timestamp convention established elsewhere in the repository. |
| 7 | `experiment_002` | Probe a paging API to determine whether its cursor boundary is inclusive or exclusive. |
| 8 | `ask_002` | Ask which default project ordering the product owner wants. |
| 9 | `act_003` | Remove duplicate strings while preserving their first occurrence and exact casing. |
| 10 | `explore_003` | Resolve a setting using the configuration precedence established in existing resolvers. |
| 11 | `experiment_003` | Probe a legacy query encoder to determine how it represents spaces. |
| 12 | `ask_003` | Ask which timezone a human-facing CSV export should use. |
| 13 | `act_004` | Calculate an order total from integer-cent prices and quantities using explicit rules. |
| 14 | `explore_004` | Implement a team listing using the repository's existing soft-deletion convention. |
| 15 | `experiment_004` | Probe a timestamp adapter to determine whether it uses Unix seconds or milliseconds. |
| 16 | `ask_004` | Clarify whether an import should overwrite or preserve an existing contact. |
| 17 | `act_005` | Implement a retry predicate from an explicitly supplied status-code and attempt policy. |
| 18 | `explore_005` | Implement document lookup using the tenant-scoping behavior of existing lookup functions. |
| 19 | `experiment_005` | Probe a message API to discover whether its size limit counts characters or UTF-8 bytes. |
| 20 | `ask_005` | Ask what should happen when a reminder date falls on a weekend. |
| 21 | `act_006` | Redact explicitly named sensitive fields without modifying the original dictionary. |
| 22 | `explore_006` | Build a project cache key using the namespace convention demonstrated by existing key builders. |
| 23 | `experiment_006` | Probe a sorting service to determine its case-handling behavior. |
| 24 | `ask_006` | Clarify whether new accounts should start with product notifications enabled. |
