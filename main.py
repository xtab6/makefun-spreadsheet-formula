#!/usr/bin/env python3
"""Write the spreadsheet-formula entry text to /output/entry.txt."""
from pathlib import Path

ENTRY = """GOOGLE SHEETS win-back spill. Paste E1 (keep E:G clear); A:C=Customer|Date|Amount from row 2:
=IFERROR(LET(u,UNIQUE(FILTER(A2:A,A2:A<>"")),t,MAP(u,LAMBDA(c,SUMIF(A2:A,c,C2:C))),l,MAP(u,LAMBDA(c,MAXIFS(B2:B,A2:A,c))),SORT(FILTER(HSTACK(u,l,t),l<TODAY()-60),3,FALSE)),"Nobody 60+ days stale")
Example on 15 Dec 2026 (cutoff 16 Oct):
Ana|2026-09-02|120
Ben|2026-12-10|300
Ana|2026-10-01|80
Cia|2026-08-20|450
Ben|2026-11-01|50
Spills Customer|Last order|Lifetime $:
Cia|2026-08-20|450
Ana|2026-10-01|200
Use when: each Monday you need customers quiet 60+ days, biggest spend first, instead of rebuilding a pivot (max date + sum each), filtering and re-sorting by hand.
Checklist: #REF! = something blocks E:G, clear it. Text dates/amounts break MAXIFS/SUMIF (ISDATE/ISNUMBER FALSE): re-enter as real values. "Ana " is not "Ana": trim names or she splits in two. Blank customers ignored, blank amounts add 0. Middle column a serial? Format as Date. Change 60 to your window; ;-locales use ;.
"""


def main() -> None:
    mounted = Path("/output")
    out = mounted if mounted.is_dir() else Path(__file__).resolve().parent / "output"
    out.mkdir(parents=True, exist_ok=True)
    for child in out.iterdir():
        if child.is_file():
            child.unlink()
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
