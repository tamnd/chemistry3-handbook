"""P6, Chapter 5, fig:stp-lines. The strengths of twelve lines of CO without the light, against (J + 1) squared."""

import csv
from pathlib import Path

from _p6_05 import FULL, GREY, SMALL, WAY, graph, log10, page, words

from chb.figlib import figure

ROWS = list(csv.DictReader(l for l in (Path(__file__).parents[2] / "data/P6/co-line-strengths/extract/lines.csv").open()
                           if not l.startswith("#")))


@figure("p6-05-line-strengths-of-co", size=(FULL, 3.0), kind="graph",
        alt="Twelve points on a straight falling line, from minus 5.01 at 1 to minus 5.60 at 144. The slope is minus 0.004092.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.8, 1.35, 12.9, 6.8), (0, 150), (-5.65, -4.97), [0, 25, 50, 75, 100, 125, 150], [-5.6, -5.4, -5.2, -5.0], "$(J+1)^2$",
              r"$y$, the strength without the light")
    pts = [((j + 1) ** 2, float(r["log10_strength"]) - 3 * log10(j + 1)) for j, r in enumerate(ROWS[:12])]
    slope = (pts[-1][1] - pts[0][1]) / 143
    assert round(slope, 6) == -0.004092
    c.segment(g(*pts[0]), g(*pts[-1]), color=WAY, width=1.1)
    for j, p in enumerate(pts):
        c.circle(g(*p), 0.09, color=WAY, fill="white", width=1.2, layer=4)
        if j in (0, 3, 6, 9, 11):
            words(c, g(*p)[0] + 0.15, g(*p)[1] + 0.27, f"$J = {j}$", pos="right", size=SMALL)
    words(c, *g(70, -5.07), "slope $-0.004092$, and so 293.6 K", pos="right", color=WAY)
    words(c, *g(2, -5.5), "open rings: computed, not measured", pos="right", size=SMALL, color=GREY)
