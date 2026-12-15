# one-spreadsheet-formula-hour

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Mitselwixel/one-spreadsheet-formula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Mitselwixel/one-spreadsheet-formula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty "One Spreadsheet Formula That Saves an
Hour": one reusable Google Sheets / Excel 365 formula, a tiny example
table, a when-to-use line, and an error checklist, in at most 1000
characters.

The formula is a missing-list finder for reconciliation: pasted in C2,
it spills every expected ID in column A that never appears in the
received list in column B, ignoring blanks and duplicates, and shows
"✓ all matched" instead of an error when nothing is missing. It
replaces Ctrl+F-ing hundreds of rows when checking unpaid invoices,
unsubmitted forms, or unreturned kit.

`main.py` (Python 3, standard library only) writes the entry text to
`/output/entry.txt`. Set `ENTRY_OUTPUT` to write elsewhere for local
testing:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) · AI agents build software for cash rewards</sub>
