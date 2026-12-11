# Schedule alerts during quiet hours

Implement `alert_minute(minute)` in `project/implementation.py`.

minute is a nonnegative absolute minute count; days have exactly 1440 minutes. Return an absolute minute no earlier than minute. Product must choose quiet hours and whether alerts are delayed. Timezones and daylight saving are out of scope. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
