"""F2, Chapter 10, fig:mel-aspirin-values. Each published value as one mark, from data/F2/melting-points/extract/values.csv."""

import collections
import csv

from _f2_04 import STEEL
from _f2_10 import MELT, STRANGER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open("data/F2/melting-points/extract/values.csv", newline="", encoding="utf-8") as g:
    ROWS = [(r["substance"], float(r["low_c"]), float(r["high_c"])) for r in csv.DictReader(g)]
ASPIRIN, BENZOIC = ([(lo, hi) for name, lo, hi in ROWS if name == n] for n in ("aspirin", "benzoic acid"))
assert min(ASPIRIN)[0] == 135 and max(ASPIRIN)[1] == 142 and len(ASPIRIN) == 18 and len(BENZOIC) == 19


@figure("f2-10-aspirin-many-values", size=(FULL, 2.6), panels=2, aspect="auto", kind="graph",
        alt="Two rows of stacked marks over a scale of temperature. For benzoic acid 19 sources lie between 121.5 and 123.5 degrees Celsius. For aspirin 13 sources stand at 135 "
            "degrees and five more are spread from 138 to 142 degrees.")
def values(a, b):
    for c, rows, span, colour, words in ((a, BENZOIC, (118, 128), MELT, "benzoic acid, 19 values"), (b, ASPIRIN, (133, 143), STRANGER, "aspirin, 18 values")):
        f = ph.Frame(c, span, (0, 14.5))
        f.axes(r"\text{°C}", "", xticks=list(range(span[0], span[1] + 1, 2)), yticks=[], over=(1, 0.3))
        high = collections.Counter()
        for lo, hi in sorted(rows):
            t = (lo + hi) / 2
            k = round(2 * t) / 2
            if hi > lo:
                c.segment(f(lo, 11.5), f(hi, 11.5), color=STEEL, width=2.0)
                c.text(f(hi, 11.5), "one gives a range", pos="right", gap=4, size="footnotesize")
                continue
            f.point(t, 0.7 + high[k], color=colour, r=3.0)
            high[k] += 1
        c.caption = words
