# Summarize signed ledger entries

Implement `ledger_totals(entries)` in `project/implementation.py`.

Records contain currency (case-sensitive string) and amount (signed integer cents). Sum per currency and omit currencies with a zero net total. Return rows with currency and total_cents sorted by currency. Do not net different currencies together.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
