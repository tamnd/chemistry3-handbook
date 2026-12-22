"""F4, Chapter 8, fig:chn-lab-ratios. The ratios of the printed counts of 1931, with the misprint for 19 carbons and without it."""

import csv
from pathlib import Path

from _f4_chain import COUNT, MARK, PLUS, page

from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data" / "F4" / "alkane-counts-1931" / "extract" / "printed.csv"
with DATA.open(newline="", encoding="utf-8") as file:
    PRINTED = {int(r["carbons"]): int(r["henze_blair_1931"]) for r in csv.DictReader(file)}
MENDED = PRINTED | {19: 148284}
FIRST, LAST, LOW, HIGH = 10, 20, 2.10, 2.50


@figure("f4-08-lab-ratios", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A graph of the ratio of each number of alkanes to the one before it, from 10 to 20 carbons. The dots jump up and down at 10 "
            "to 12 carbons and then rise evenly to 2.47. At 19 and 20 carbons two crosses, from the printed number, lie below and above "
            "the open circles of the repaired number.")
def lab_ratios(c):
    page(c, FULL, 2.75)
    x = lambda n: 1.7 + 1.1 * (n - FIRST)
    y = lambda r: 1.25 + 4.9 * (r - LOW) / (HIGH - LOW)
    for k in range(5):
        r = LOW + 0.1 * k
        c.segment((1.35, y(r)), (13.1, y(r)), color="muted", width=0.5)
        c.text((1.2, y(r)), f"{r:.1f}", pos="left", gap=0, size="footnotesize")
    for n in range(FIRST, LAST + 1):
        c.text((x(n), 0.95), str(n), size="footnotesize")
    c.text((7.2, 0.4), "carbons", size="footnotesize")
    c.text((1.35, 6.5), "ratio to the number before", pos="right", gap=0, size="footnotesize")
    good = [(x(n), y(MENDED[n] / MENDED[n - 1])) for n in range(FIRST, LAST + 1)]
    c.polyline(good, color="muted", width=0.8)
    for n, p in zip(range(FIRST, LAST + 1), good, strict=True):
        if n < 19:
            c.circle(p, 0.08, fill=MARK, color=MARK)
        else:
            c.circle(p, 0.1, fill="white", color=PLUS, width=1.3)
            q = (x(n), y(PRINTED[n] / PRINTED[n - 1]))
            for s in (-1, 1):
                c.segment((q[0] - 0.1, q[1] - 0.1 * s), (q[0] + 0.1, q[1] + 0.1 * s), color=COUNT, width=1.5)
    c.text((x(19) + 0.1, y(PRINTED[19] / PRINTED[18]) - 0.75), "147,284", color=COUNT, size="footnotesize")
    c.text((x(19) - 0.25, y(MENDED[19] / MENDED[18]) + 0.25), "148,284", pos="left", gap=0, color=PLUS, size="footnotesize")
