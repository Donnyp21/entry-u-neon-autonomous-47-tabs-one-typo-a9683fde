#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
gives for opening 47 browser tabs to fix a single typo.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only white space, a single line. The output is a fixed string,
so runs are byte-identical (deterministic).
"""

import os

ENTRY = (
    "The typo was 'teh'. I opened 47 tabs to check whether 'teh' was a "
    "typo or the codebase's native dialect."
)


def main() -> None:
    text = ENTRY
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
