"""F3, Chapter 6, fig:prp-cloud-of-pairs. Rayleigh's globe of 1892: the empty and the full weighing of each pair."""

import csv
import statistics
from math import hypot

from _f3_06 import LATER, MEAN, READ
from _f3_05 import ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with (ROOT / "data/F3/rayleigh-1892-globe/extract/globe.csv").open(encoding="utf-8") as _f:
    ROWS = list(csv.DictReader(_f))
PAIRS = []
for _i, _r in enumerate(ROWS):
    if _r["state"] == "full":
        _near = [float(ROWS[j]["corrected_g"]) for j in (_i - 1, _i + 1) if j < len(ROWS)]
        PAIRS.append((1000 * (statistics.mean(_near) - 2.908), 1000 * (float(_r["corrected_g"]) - 0.532)))
S_E, S_F = (statistics.stdev(v) for v in zip(*PAIRS, strict=True))
DIFFER = [a - b for a, b in PAIRS]
assert f"{len(PAIRS)} {S_E:.2f} {S_F:.2f} {hypot(S_E, S_F):.2f} {statistics.stdev(DIFFER):.2f}" == "7 0.78 0.81 1.13 0.16"


@figure("f3-06-cloud-of-pairs", size=(FULL * 0.95, 2.9), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Left, seven points of full globe against empty globe, both in milligrams from 0 to 3. Three lie near 1 and 0.4, four near 2.4 and 1.9, close to "
            "a line that rises. Right, the seven differences minus their mean, all close to zero on a scale of the same length.")
def cloud_of_pairs(cs):
    f = ph.Frame(cs[0], (0, 3), (0, 3))
    f.axes("", "", xticks=(0, 1, 2, 3), yticks=(0, 1, 2, 3), over=(0, 0))
    gap = statistics.mean(DIFFER)
    cs[0].segment(f(gap, 0), f(3, 3 - gap), color="muted", width=0.8, dash="dashed")
    for a, b in PAIRS:
        cs[0].point(f(a, b), r=2.8, color=READ)
    cs[0].text(f(1.5, -0.52), "empty globe, mg above 2.9080 g", color=LATER)
    cs[0].text(f(0, 3.25), "full globe, mg above 0.5320 g", pos="right", gap=0, color=READ)
    cs[0].caption = "each pair is a point"
    g = ph.Frame(cs[1], (0.3, 7.7), (-1.5, 1.5))
    g.axes("", "", xticks=(1, 2, 3, 4, 5, 6, 7), yticks=(-1, 0, 1), yticklabels=["−1", "0", "1"], over=(0, 0))
    cs[1].segment(g(0.3, 0), g(7.7, 0), color="muted", width=0.8, dash="dashed")
    for k, d in enumerate(DIFFER, 1):
        cs[1].point(g(k, d - gap), r=2.8, color=MEAN)
    cs[1].text(g(4, -2.02), "number of the pair")
    cs[1].text(g(0.3, 1.75), "difference minus its mean, mg", pos="right", gap=0, color=MEAN)
    cs[1].caption = "the difference of each pair"
