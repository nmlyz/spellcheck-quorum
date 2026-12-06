#!/usr/bin/env python3
"""spellcheck-quorum: one line about a typo, written to one file.

The line reports a spellchecker's 51% confidence in flagging 'teh'
and the 47 tabs opened to form a quorum. No network, no randomness,
and no clock reading: every run produces exactly the same bytes.
"""

import os
import sys

LINE = (
    "My spellchecker flagged 'teh' at 51% confidence, "
    "so I opened 47 tabs to form a quorum."
)
MAX_CHARS = 200


def audit(line):
    """Return a list of gate violations for the line."""
    violations = []
    if not 1 <= len(line) <= MAX_CHARS:
        violations.append("the line is outside the 1-200 character gate")
    if line.strip() != line:
        violations.append("the line has edge whitespace")
    if "\n" in line or "\r" in line:
        violations.append("the line spans more than one line")
    if "  " in line:
        violations.append("the line contains a double space")
    if "'teh'" not in line or "47 tabs" not in line:
        violations.append("the line lost its typo or its tab count")
    if not line.endswith("form a quorum."):
        violations.append("the line lost its closing quorum")
    return violations


def main():
    violations = audit(LINE)
    if violations:
        for violation in violations:
            print(violation, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = LINE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise OSError("written bytes differ from the line")
    print(f"quorum line ready: {len(LINE)} characters at {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
