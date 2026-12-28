"""B3, Chapter 2, fig:dhm-data. Fifteen short helices of data/B3/short-helices (Yushin and others 2023, CC BY 4.0), all those with two different strands. The measured values are turned from kcal to kJ; the sums are those of _b3_02.whole."""

import csv
from pathlib import Path

from _b3 import DNA, PHOSPHORUS, page
from _b3_01 import plot, words
from _b3_02 import turned, whole
from _b3_numbers import CALORIE
from chb.figlib import FULL, figure

FILE = Path(__file__).resolve().parents[2] / "data" / "B3" / "short-helices" / "extract" / "helices.csv"


def helices():
    """(number of hydrogen bonds, measured, added), both in kJ/mol with a plus for what holds."""
    out = []
    for r in csv.DictReader(FILE.open(encoding="utf-8")):
        s = r["sequence"]
        if s != turned(s):
            out.append((2 * len(s) + sum(a in "GC" for a in s), -CALORIE * float(r["dG37_kcal_mol"]), -whole(s)))
    return out


@figure("b3-02-data-measured-and-added", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two graphs with the same fifteen points. Left, against the number of hydrogen bonds, the points lie up to fifteen kilojoules per mole beside the line through zero. Right, against the sum over the steps, they lie close to the line where measured and added are equal.")
def measured_and_added(c):
    page(c, FULL, 3.1)
    rows = helices()
    slope = sum(n * m for n, m, _ in rows) / sum(n * n for n, _, _ in rows)
    if len(rows) != 15 or abs(slope - 1.707) > 0.002:
        raise ValueError(f"{len(rows)} helices, {slope} kJ/mol for a bond")
    lo, hi = 0, 90
    ticks = [0, 20, 40, 60, 80]
    at = plot(c, 1.0, 1.35, 5.2, 5.2, (0, 50), (lo, hi), [0, 10, 20, 30, 40, 50], ticks)
    c.segment(at(lo / slope, lo), at(50, 50 * slope), color=PHOSPHORUS, width=1.6)
    for n, m, _ in rows:
        c.circle(at(n, m), 0.09, fill=DNA, color="white", width=0.6)
    words(c, 3.6, 0.45, "number of hydrogen bonds")
    q = at(4, 78)
    words(c, q[0] - 0.2, q[1], f"{slope:.1f} kJ/mol", "right", PHOSPHORUS)
    words(c, q[0] - 0.2, q[1] - 0.42, "for each bond", "right", PHOSPHORUS)
    at = plot(c, 8.0, 1.35, 5.2, 5.2, (lo, hi), (lo, hi), ticks, ticks)
    c.segment(at(lo, lo), at(hi, hi), color=PHOSPHORUS, width=1.6)
    for _, m, a in rows:
        c.circle(at(a, m), 0.09, fill=DNA, color="white", width=0.6)
    words(c, 10.6, 0.45, "sum over the steps, kJ/mol")
    words(c, 11.3, 6.05, "equal", "right", PHOSPHORUS)
    for x in (0.4, 7.4):
        words(c, x, 6.95, "measured, kJ/mol", "right")
