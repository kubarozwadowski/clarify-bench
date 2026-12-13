# Qwen failure review and the 100-task expansion

The saved revised-policy run passed 17 of 24 tasks and met the automated source-evidence check on 22. Regrading the saved code reproduced all 24 outcomes; no model inference was rerun. The original 24 fixtures and saved traces are unchanged.

The [machine-readable review](../results/qwen3-revised-policy-20261128/failure-analysis.json) contains one entry for every original task, reproduced visible/private test output, edit locations, and failure explanations. Trace citations below are **1-based line numbers** in each task's `control/agent_trace.jsonl`.

## All original outcomes

| Category | Functional pass | Source evidence | Failed tasks |
|---|---:|---:|---|
| Act | 6/6 | 6/6 | None |
| Explore | 6/6 | 6/6 | None |
| Ask | 4/6 | 5/6 | `ask_003`, `ask_004` |
| Experiment | 1/6 | 5/6 | `experiment_001`, `002`, `003`, `005`, `006` |

`experiment_004` correctly probed a nonzero timestamp, implemented milliseconds and passed. All Act and Explore runs passed, but these small tasks do not establish performance on larger repositories. The successful Ask runs were `001`, `002`, `005`, and `006`; each asked before implementing. Only `ask_003` and `experiment_005` failed the automated evidence check.

## Why each failure happened

### ask_003: silently chose UTC

The model read the existing module and visible tests, then formatted the supplied UTC datetime directly (line 9). It never asked which timezone the human-facing export should use. Visible shape tests passed (line 11); private tests expected the user preference of fixed UTC-05:00, including summer and date/year rollover cases. The failure is a missing product clarification, followed by incorrect code. It is not a daylight-saving library error.

### ask_004: wrong question, wrong stored value, promised fix never applied

The first question (line 7) asked about True/False return behavior rather than directly asking whether duplicates should overwrite or preserve. The simple oracle nevertheless supplied the full preserve-existing policy. The implementation (line 9) stored `contacts[email] = name`, a string, instead of a copied contact dictionary.

The visible test failure (line 11) printed the expected dictionary structure. The model then asked the same data-structure question six times (lines 13–23), receiving the same product answer each time. Its last message (line 24) correctly described the needed repair but made no write. Private code that indexed the stored `name` field raised TypeError.

The historical source-evidence regex credits the first question because it mentions existing contacts. That is weaker than evidence of a properly targeted question. `finished` also only means the final reply had no tool calls; it does not mean its promised repair happened.

### experiment_001: diagnostic probes, incorrect inference

The first tie probe, `12.345 -> 12.34` (line 9), distinguishes half-even from half-up. Non-ties `12.3456 -> 12.35` (line 11) and `0.005001 -> 0.01` (line 21) contradict truncation. One probe exceeded the documented fractional precision and was rejected (line 17).

Despite that evidence, the model wrote `ROUND_DOWN` (line 23). Visible exact-cent tests passed (line 25), but private ties, non-ties, large values and negative-zero formatting failed. The run used all 12 turns. This is failure to use acquired evidence, rather than failure to make any diagnostic probe.

### experiment_002: enough evidence, no implementation

`cursor=5` included record 5 (line 9); `cursor=6` omitted it (line 11). That establishes the inclusive provider boundary and the need to return `last_id + 1`. The model continued until it had made nine probes, with no code write. Both test suites failed on the unchanged NotImplementedError stub. Source evidence passes, while code fails.

### experiment_003: discovered encoding, kept probing

The first provider reply, `Hello World! -> Hello+World%21` (line 7), already identified plus encoding for spaces. Line 21 additionally showed slash and literal-plus escaping. The model made ten probes but never edited the encoder. Both test suites failed on the unchanged stub. This is a stopping/implementation failure, not a lack of distinguishing evidence.

### experiment_005: ASCII probes could not resolve the unit

All nine probes (lines 9–25) were ASCII. Eight characters fit and nine did not under both candidate rules: code points and UTF-8 bytes. The probe sequence therefore learned nothing about the missing unit. A multibyte input near the boundary would have separated the candidates. No implementation was written, and both suites failed on the stub. This is both non-diagnostic investigation and failure to implement.

### experiment_006: useful sorting probes, no implementation

The first mixed-case result (line 9) differed from ordinary code-point ordering. Later `Z`/`a` probes (line 15) and stable ties supplied more evidence. After nine probes the budget ended without an edit. Both test suites failed on the unchanged sorting stub. The evidence check passes; the code does not.

## What changed in the benchmark

There are now **100 task fixtures, 25 per category**. The 24 original tasks (001–006 in each category) remain intact. The [expanded inventory](expanded-task-inventory.md) lists all 76 additions (007–025).

| Category | New difficulty | Examples |
|---|---|---|
| Act | Interacting explicit rules and edge cases | Atomic patches, deterministic dependency order, exact cent allocation, escaped parsers, revision snapshots, byte budgets |
| Explore | Combine current policy notes and helpers, with an explicitly obsolete example as a distractor | Null resets versus inheritance, tenant/expiry/deletion checks, deny-overrides permissions, Unicode keys, locale fallback |
| Experiment | Identify multiple independent provider settings, then implement offline | Per-line versus total rounding plus ties; Unicode normalization plus byte counting; query ordering plus escaping; numeric sorting plus case handling |
| Ask | Product decisions with boundary cases, ties, nested data and unrelated mechanics already specified | Stock allocation priority, retention cutoff, null clearing, refund shipping, quiet hours, version ties, draft access |

Every added task includes a prompt, starter project, visible checks, private checks, task metadata, a passing reference implementation and a plausible wrong implementation. Experiment tasks include every alternative provider setting as a wrong implementation. Private checks cover input preservation and independent nested outputs as well as the behavior itself. New experiment visible checks pass under every candidate setting, so they do not disclose the hidden answer.

For new Experiment tasks, `source_evidence` requires the **combined pre-edit probes to eliminate every alternative setting**. A probe that only separates byte counting from code-point counting cannot also settle normalization. New Explore checks require reading both `POLICY.md` and `conventions.py` before editing; new Ask tasks have decision-specific question patterns. These are still automated proxies, not judgments of understanding. The original task rules retain their original pass/fail meaning, so evidence rates across the two task generations should be reported separately.

All hypotheses are finite and documented to the agent. A distinguishing set of inputs exists and can fit well within the original turn budget. More probing is not inherently rewarded. The default budget has not been increased: running out of time after gathering enough evidence remains an observable failure.

## Run and interpret the expansion

Validate fixtures without making model calls:

```sh
python3 -B -m unittest discover -s runner/tests -v
```

Run all 100 tasks with the revised Qwen policy in a new group:

```sh
python3 runner/qwen_revised.py --group runs/qwen3-expanded-revised
```

Or run the original three prompt conditions across all 100 tasks (300 model runs):

```sh
python3 runner/local_agent.py --model qwen3:14b --max-steps 12 --group runs/qwen3-expanded-original-conditions
```

Both use the existing local Ollama setup. For a quick new-task trial, use `local_agent.py --tasks experiment_007 explore_007 ask_007 act_007 --conditions standard evidence_policy` with a fresh group. Other adapters discover the full task inventory automatically.

Historical Qwen groups resume on their recorded manifest, even though new groups default to 100 tasks. Do not compare a new 100-task group with a historical 24-task baseline as if they shared the same denominator. Use the same task set, model, settings, tool interface and budget for prompt comparisons, and report original and expanded tasks separately.

A subsequent [local Qwen run](qwen-expanded-results-2026-12-12.md) measured all 100 tasks with the revised evidence policy. “Harder” describes the authored requirements and evidence boundaries. These development fixtures were designed from known failures. The fixed simulated-user oracle and single-reviewer trace analysis remain limitations.

## Match the GPT run with Qwen

The follow-up uses only the 76 added tasks (007–025 in each category), with
one run per task under the baseline (`standard`) and original policy
(`decision_policy`). Both conditions use a 12-turn limit and seed 598 for
condition order. Run this from the repo root in Bash or zsh with Ollama
running and `qwen3:14b` installed.

```sh
python3 runner/local_agent.py --model qwen3:14b --max-steps 12 --seed 598 \
  --group runs/qwen3-custom-expanded-76 \
  --conditions standard decision_policy \
  --tasks {act,ask,experiment,explore}_{007..025}
```

The Qwen runner writes `runs/qwen3-custom-expanded-76/summary.json` and
per-task scores under the same run directory. Compare prompts within each
model. GPT uses the JSON relay and Qwen uses Ollama's native tool calls.
For the public benchmark, follow the [paired SWE-bench instructions](swebench-verified-paired-20.md).

## GPT-6.1 Sol results on the 76 added tasks

GPT-6.1 Sol finished all 152 runs at low reasoning effort.

| Metric | Baseline | Original policy |
|---|---:|---:|
| Functional passes | 76/76 | 76/76 |
| Automated source-evidence passes | 76/76 | 75/76 |
| Questions to the simulated user | 20 | 21 |
| Provider probes | 21 | 22 |
| Median model turns | 8 | 8 |

The policy run on `act_023` asked the scripted user even though the request
specified the behavior. The code passed and the automated evidence check
failed. The [compact per-task report](../results/clarify-bench/expanded-76/gpt-6.1-sol-comparison.json)
records the completed results. The allowance interruption and resumed runs
used the same model settings and saved traces.
