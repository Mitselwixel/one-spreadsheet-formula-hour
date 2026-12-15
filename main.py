#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour — make.fun entry.

Writes the entry text to /output/entry.txt: a single copy-paste
Sheets / Excel 365 formula that spills every expected ID missing
from a received list, with a tiny example table, a when-to-use
line, and an error checklist. The example was verified by
simulating the formula's logic (FILTER keeps non-blank A values
whose COUNTIF in B is zero, UNIQUE collapses repeats, IFERROR
turns the no-match error into an "all matched" message) over the
table shown, plus all-matched, blank, duplicate, and leading-zero
cases.

Deterministic and stdlib-only: the text is a constant, so every
run writes identical bytes. ENTRY_OUTPUT overrides the output
path for local testing; the grader path is /output/entry.txt.
"""

import os

ENTRY = """\
THE MISSING-LIST FINDER (Sheets / Excel 365)
In C2; spills every expected ID that never arrived:
=IFERROR(UNIQUE(FILTER(A2:A,(A2:A<>"")*(COUNTIF(B2:B,A2:A)=0))),"✓ all matched")

A Expected | B Received | C Missing
INV-104    | INV-105    | INV-104
INV-105    | INV-107    | INV-106
INV-106    |            |
INV-105    |            |
(blank)    |            |
A duplicates/blanks ignored; B extras (INV-107) fine; none missing → "✓ all matched", not an error.

When: reconciling 500 expected IDs against what arrived — unpaid invoices, unsubmitted forms, unreturned kit — not Ctrl+F-ing every row.

Checklist:
• Both ranges start at row 2, or the header shows as "missing".
• IDs as text both sides: as numbers, 00123 collapses to 123 and falsely matches; trim pasted trailing spaces.
• Whole columns swallow notes typed below the data — keep notes elsewhere.
• UNIQUE hides duplicate counts in A; drop it if duplicates matter.
• Keep cells under C2 empty or the spill blocks (#REF!)."""


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) + 1 <= 1000, "entry outside the 1-1000 character gate"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # The output file itself (never its directory) is made
    # world-readable so the grader, running as another user, can
    # read it.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
