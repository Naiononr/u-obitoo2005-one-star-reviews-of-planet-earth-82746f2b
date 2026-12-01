#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single line of text (151 chars, within the 1-159 gate) to
/output/entry.txt: the funniest one-line 1-star review of Planet Earth.
Stdlib only, deterministic, fixed line. No network, no randomness, no
clock reads: the same line every run.
"""

import os
import tempfile

LINE = (
    "One star for Earth. Great views, terrible landlord: "
    "the heating's been broken since the ice age, "
    "the neighbours are at war, and checkout is extinction."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_line(line):
    """Check the kit gate: UTF-8, 1-159 chars, not only whitespace, one line."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= 159:
        return False
    if not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")
    return True


def main():
    if not validate_line(LINE):
        raise SystemExit("entry line fails the kit gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
