# Expand escaped templates once

Implement `render_template(text, values)` in `project/implementation.py`.

Replace ${name} with str(values[name]); missing names raise KeyError. $$ emits one literal dollar. A dollar not followed by $ or { remains literal. An unclosed ${ raises ValueError; empty names are valid keys. Never expand replacement values a second time.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
