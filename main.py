#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — entry program.

Writes one debugging rule (a single sentence, under 200 characters)
to /output/entry.txt.
"""

import os

ENTRY = (
    "When a call succeeds but nothing changed, stop trusting the return code "
    "and verify the side effect itself — check the row, the file, or the "
    "queue actually moved."
)


def main() -> None:
    # Self-check against the competition gate before writing anything:
    # one sentence, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {output_path}")


if __name__ == "__main__":
    main()
