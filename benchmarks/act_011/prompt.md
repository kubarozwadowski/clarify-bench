# Parse escaped key-value records

Implement `parse_fields(text)` in `project/implementation.py`.

Fields are separated by unescaped semicolons; the first unescaped equals sign divides key from value. Backslash escapes ONLY backslash, semicolon, or equals. Reject dangling/unknown escapes, empty keys, and nonempty fields without equals using ValueError. Ignore empty fields; later duplicate keys replace earlier values. Preserve whitespace.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
