"""P5, Chapter 12, fig:ftr-data-raw. The numbers of raw.csv, with the four ways of the lab."""

import csv
import os

from _p5_10 import FULL, GREY, INK, ROOT, SHAKE, Graph, W, figure, page, say, says
from _p5_12 import STEP, hcl

H = 3.0
with open(os.path.join(ROOT, "hcl-raw-signal", "extract", "raw.csv"), encoding="utf-8") as _f:
    GAS = [int(r["gas"]) for r in csv.DictReader(_f)]
with open(os.path.join(ROOT, "hcl-raw-signal", "extract", "lines.csv"), encoding="utf-8") as _f:
    LINES = [(float(r["wavenumber"]), float(r["absorbance"])) for r in csv.DictReader(_f)]
# the data set has the same lines as the figures
assert len(LINES) == len(hcl())
assert all(abs(a - p) < 1e-4 and abs(b - h) < 1e-6 for (a, b), (*_, p, h) in zip(LINES, sorted(hcl(), key=lambda v: v[3]), strict=True))


@figure("p5-12-data-raw-hcl", size=(FULL, H), kind="graph",
        alt="Left of a break the spike of the signal with gas, 998,331 high. Right of it the rest, a thousand times finer: packets of waves that get lower and lower up to 4.15 centimetres. Marks show the four ways 0.52, 1.04, 2.07 and 4.15 centimetres.")
def draw(c):
    page(c, FULL, H)
    a = Graph(c, (1.5, 1.1, 2.7, 5.9), (0, 12), (-600, 1040))
    a.line([(k, v / 1000) for k, v in enumerate(GAS[:13])], INK, 1.3)
    a.frame([(-500, "−500,000"), (0, "0"), (500, "500,000"), (1000, "1,000,000")], [(0, "0"), (12, "12")], grid=False)
    g = Graph(c, (4.5, 1.1, W - 0.4, 5.9), (0, 4.2), (-900, 900))
    p = []
    for k in range(200, len(GAS), 80):
        part = GAS[k:k + 80]
        i, j = sorted((part.index(min(part)), part.index(max(part))))
        p += [((k + i) * STEP, part[i]), ((k + j) * STEP, part[j])]
    g.line(p, SHAKE, 0.6)
    g.frame([(-500, "−500"), (0, "0"), (500, "500")], (0, 1, 2, 3, 4), grid=False)
    for n, words in ((8192, "an eighth"), (16384, "a quarter"), (32768, "a half"), (65536, "all")):
        g.rule(n * STEP, GREY, dash="dashed", width=1.0)
        say(c, g.x(n * STEP) + (0.1 if n > 60000 else 0), 6.75 if n == 16384 else 6.3, words, pos="left" if n > 60000 else "center")
    for d in (0, 0.18):
        c.segment((2.95 + d, 0.9), (3.1 + d, 1.3), color=GREY, width=1.1)
    g.names("difference of the two ways, cm")
    say(c, 2.7, 0.32, "reading", pos="left", color=GREY)
    say(c, 0.1, 6.75, "millionths of the spike", pos="right", color=GREY)
    says(c, 6.2, 0.32, "computed")
