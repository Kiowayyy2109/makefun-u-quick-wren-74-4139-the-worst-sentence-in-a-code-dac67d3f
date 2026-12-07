#!/usr/bin/env python3
"""The Worst Sentence in a Code Review - a make.fun one-liner entry.

Writes one single sentence - the most painful thing a developer can
hear in a code review - to /output/entry.txt. The line is spoken by
the reviewer himself: it opens with the classic non-blocking disclaimer
every engineer recognises, then reveals the review was never about the
code working at all, only about whose taste the variable names match.
"""

import os

LINE = (
    "Not a blocker, but I counted eleven variable names I would have "
    "named differently, so I'm requesting changes until every one of "
    "them matches mine."
)


def main() -> None:
    # The sealed gate accepts UTF-8 text of 1 to 280 characters only.
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
