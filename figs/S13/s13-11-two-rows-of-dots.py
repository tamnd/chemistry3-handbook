"""S13, Chapter 11, fig:fam-two-rows-of-dots. The mass of one globe of nitrogen, from the air and from chemicals."""

import csv

from _s13 import page
from _s13_11 import GAS, ROOT, SALT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open(ROOT / "data/F3/rayleigh-1894/extract/weighings.csv", encoding="utf-8") as f:
    ROWS = [r for r in csv.DictReader(f) if r["electrified"] == "no"]
AIR = [float(r["mass_g"]) for r in ROWS if r["from"] == "air"]
MADE = [float(r["mass_g"]) for r in ROWS if r["from"] != "air"]
A, B = sum(AIR) / len(AIR), sum(MADE) / len(MADE)
assert (len(AIR), len(MADE), f"{A:.4f}", f"{B:.4f}", f"{1000 * (A - B):.1f}") == (12, 8, "2.3102", "2.2995", "10.7")
assert round(1000 * (min(AIR) - max(MADE))) == 8


@figure("s13-11-two-rows-of-dots", size=(FULL, 2.5), panels=1, kind="graph",
        alt="A line of mass from 2.296 to 2.313 grams with two rows of dots. The twelve dots of nitrogen from the air stand close together "
            "near 2.310 grams. The eight dots of nitrogen from chemicals stand farther to the left, near 2.2995 grams. Between the two rows "
            "there is a gap of 8 milligrams with no dot in it.")
def rows(c):
    page(c, FULL, 2.5)
    f = ph.Frame(c, (2.296, 2.313), (0, 3), box=(3.0, 1.1, 12.4, 4.9))
    y0 = f(0, 0)[1]
    c.path([(3.0, y0), (12.65, y0)], color="ink", width=1.0, arrow="->")
    for v in (2.296, 2.300, 2.304, 2.308, 2.312):
        x = f(v, 0)[0]
        c.segment((x, y0), (x, 5.1), color="light", width=0.6)
        c.segment((x, y0 - 0.08), (x, y0 + 0.08), color="ink", width=0.8)
        c.label((x, y0), f"{v:.3f}", pos="below", size="footnotesize", gap=4, tick=True)
    c.text((12.75, y0), "grams", pos="right", gap=1, size="footnotesize")
    for values, y, colour, words in ((AIR, 2, GAS, "nitrogen from the air"), (MADE, 1, SALT, "nitrogen from chemicals")):
        seen = {}
        for v in sorted(values):
            k = round(v / 0.0002)
            seen[k] = seen.get(k, 0) + 1
            p = f(v, y)
            c.circle((p[0], p[1] + 0.24 * (seen[k] - 1)), 0.1, fill=colour, color="white", width=0.4)
        a, b = words.split(" from ")
        c.text((2.8, f(0, y)[1] + 0.22), a, pos="left", gap=0, color=colour)
        c.text((2.8, f(0, y)[1] - 0.22), "from " + b, pos="left", gap=0, color=colour)
    x0, x1 = f(max(MADE), 0)[0], f(min(AIR), 0)[0]
    y = f(0, 1.5)[1]
    c.path([(x0 + 0.12, y), (x1 - 0.12, y)], color="ink", width=1.0, arrow="<->")
    c.text(((x0 + x1) / 2, y), "no dot in between", pos="above", gap=2, size="footnotesize")
