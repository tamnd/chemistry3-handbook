"""P1, Chapter 3, fig:lim-yields-of-many. The yields in the patents of 1976, in tens: as printed, and as computed by a
program from the text. The numbers are in data/P1/ord-yields."""

import csv
import math
from pathlib import Path

from _p1_03 import CO2, MARK, bar

from chb.figlib import FULL, figure, tint

ROWS = list(csv.DictReader(Path("data/P1/ord-yields/extract/yields.csv").read_text(encoding="utf-8").splitlines()))


def tens(name):
    """How many yields are above 0 and up to 10, above 10 and up to 20, and so on; the last place is above 100."""
    out = [0] * 11
    for r in ROWS:
        if r[name]:
            out[min(max(math.ceil(float(r[name]) / 10) - 1, 0), 10)] += 1
    return out


PRINTED, COMPUTED = tens("printed"), tens("computed")
assert PRINTED == [63, 57, 90, 127, 226, 276, 348, 365, 390, 378, 13]        # the table of the lab
assert COMPUTED == [31, 48, 78, 112, 137, 192, 252, 241, 288, 273, 202]


@figure("p1-03-yields-of-many", size=(FULL, 2.1), kind="graph",
        alt="Two bar charts of yields in steps of ten percent. On the left the printed yields rise from 63 products in the "
            "first ten to 390 from 80 to 90 percent, and only 13 are above 100. On the right the computed yields rise in "
            "the same way from 31 to 288, but 202 are above 100.")
def yields_of_many(c):
    for k, (title, data) in enumerate((("printed in the patent", PRINTED), ("computed by the program", COMPUTED))):
        x0, w, h = 7.4 * k, 0.55, 3.0 / 400
        for y in (100, 200, 300, 400):
            c.segment((x0, h * y), (x0 + 11.6 * w, h * y), color="muted", width=0.35)
            c.text((x0 - 0.1, h * y), str(y), pos="left", gap=1, size="footnotesize")
        for i, n in enumerate(data):
            x = x0 + w * (i + (0.4 if i == 10 else 0))
            colour = CO2 if i == 10 else MARK
            bar(c, x, 0, x + w, h * n, color=colour, width=0.8, fill=tint(colour, 0.5))
        c.segment((x0, 0), (x0 + 11.6 * w, 0), width=0.9)
        for t in (0, 20, 40, 60, 80, 100):
            c.text((x0 + w * t / 10, -0.05), str(t), pos="below", gap=2, size="footnotesize")
        c.text((x0 + 10.9 * w, h * data[10] + 0.05), str(data[10]), color=CO2, pos="above", gap=1, size="footnotesize")
        c.text((x0 + 5 * w, -0.5), "yield in percent", pos="below", gap=2, size="footnotesize")
        c.text((x0 + 10.9 * w, -0.5), "above", color=CO2, pos="below", gap=2, size="footnotesize")
        c.text((x0 + 5.5 * w, 3.15), title, pos="above", gap=2)
