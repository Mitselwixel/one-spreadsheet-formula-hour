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


def validate_entry(text: str) -> None:
    """Self-check gate mirroring the sealed scorer and the brief.

    Fails loudly before anything is written if the entry would be
    rejected (not 1-1000 UTF-8 characters, or only whitespace) or
    if any of the four required parts went missing in an edit:
    the copy-paste formula, the example table, the when-to-use
    line, and the error checklist.
    """
    payload = text + "\n"
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not 1 <= len(payload) <= 1000:
        raise ValueError(f"entry is {len(payload)} characters, gate is 1-1000")
    payload.encode("utf-8")  # must be encodable as UTF-8 text
    required = (
        "=IFERROR(UNIQUE(FILTER(",  # the formula itself, paste-ready
        "A Expected | B Received | C Missing",  # example table header
        "INV-104",  # an expected ID the example shows as missing
        "INV-106",  # the second missing ID in the example result
        "When:",  # when-to-use line
        "Checklist:",  # error checklist
    )
    missing = [part for part in required if part not in text]
    if missing:
        raise ValueError(f"entry is missing required parts: {missing!r}")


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
    validate_entry(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back what landed on disk and re-run the gate on it, so a
    # truncated or re-encoded write is caught here, not by the scorer.
    with open(output_path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match the validated text")
    validate_entry(written.rstrip("\n"))
    # The output file itself (never its directory) is made
    # world-readable so the grader, running as another user, can
    # read it.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
