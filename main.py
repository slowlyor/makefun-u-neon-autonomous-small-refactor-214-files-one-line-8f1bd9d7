"""One-line commit message entry for make.fun's
"Small Refactor, 214 Files, One Line" bounty.

Writes a single deadpan commit subject line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic,
standard library only, no network, no input files.
"""

import os

LINE = "minor cleanup: 214 files changed, all of them load-bearing, none of them mine"


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-140 chars, one line,
    # not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
