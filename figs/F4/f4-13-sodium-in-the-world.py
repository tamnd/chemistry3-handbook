"""F4, Chapter 13, fig:wor-sodium. The words for sodium in the data set element-names, counted by their beginning."""

import csv
import runpy
from collections import Counter
from pathlib import Path

from _f4_world import COUNT, MARK, PLUS, STRUT, page, tint

from chb.figlib import WIDE, figure

ROOT = Path(__file__).resolve().parents[2] / "data/F4/element-names"
KINDS = (("natr-", "natrium, natri, натрий", MARK), ("sod-", "sodium, sodio, sód", COUNT), ("the Chinese sign", "nà", PLUS), ("not placed", "", "#475569"))


FAMILY = runpy.run_path(str(ROOT / "fetch.py"))["family"]          # the same sorting as in the check of the data set
with open(ROOT / "extract/names.csv", newline="", encoding="utf-8") as f:
    FOUND = Counter(FAMILY(r["name"]) for r in csv.DictReader(f) if r["element"] == "sodium")
NUMBERS = [FOUND[k] for k in ("natr", "sod", "character", "other")]
assert NUMBERS == [81, 101, 16, 5] and sum(NUMBERS) == 203


@figure("f4-13-sodium-in-the-world", size=(WIDE, 1.75), aspect="auto", kind="graph",
        alt="Four bars. Words that begin with natr-: 81. Words that begin with sod-: 101. The Chinese sign: 16. Not placed: 5.")
def sodium_in_the_world(c):
    page(c, WIDE, 1.75)
    left, k = 3.1, 6.6 / 101
    for i, ((name, words, colour), n) in enumerate(zip(KINDS, NUMBERS, strict=True)):
        y = 3.4 - 1.08 * i
        c.polygon([(left, y), (left + k * n, y), (left + k * n, y + 0.8), (left, y + 0.8)], fill=tint(colour, 0.7), color=colour, width=0.9)
        c.text((left - 0.15, y + 0.4), STRUT + name, pos="left", gap=0)
        c.text((left + k * n + 0.15, y + 0.4), STRUT + rf"\textbf{{{n}}}", pos="right", gap=0, color=colour)
        if n > 50:
            c.text((left + 0.2, y + 0.4), STRUT + words, pos="right", gap=0)
        elif words:
            c.text((left + k * n + 0.75, y + 0.4), STRUT + words, pos="right", gap=0, color="mutedtext")
    c.segment((left, 0.0), (left, 4.4), color="muted", width=0.8)
