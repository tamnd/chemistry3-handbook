"""A1, Chapter 3, fig:std-three-runs. Three standardisations with one standard uncertainty each, their mean, and the old label."""

from _a1_03 import BASE, GREY, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

M, PURE, AIR = 204.22, 0.999934, 1.000583
RUNS = tuple(round(1000 * g * AIR * PURE / M / v, 5) for g, v in ((0.5105, 24.87), (0.5212, 25.41), (0.4987, 24.28)))
MEAN = round(sum(RUNS) / 3, 5)
ONE, ALL = 0.00144, 0.0012               # relative standard uncertainties of one run and of the mean
assert RUNS == (0.10056, 0.10049, 0.10063) and MEAN == 0.10056 and round(MEAN * ALL, 5) == 0.00012


@figure("a1-03-three-runs", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Three points with bars: 0.10056, 0.10049 and 0.10063 mol/L, each with 0.00014 to both sides. Right, the mean 0.10056 with a bar of 0.00012. A dashed line at 0.1000, "
            "the old label, lies below all bars.")
def runs(c):
    page(c, FULL, 2.2)
    f = ph.Frame(c, (0, 4), (99.9, 100.9), box=(1.9, 0.95, 12.9, 5.1))
    f.axes("", "", "", "", xticks=(), yticks=(100.0, 100.2, 100.4, 100.6, 100.8), yticklabels=("0.1000", "0.1002", "0.1004", "0.1006", "0.1008"), grid=True)
    lo, hi = f(0, 1000 * MEAN * (1 - ALL)), f(4, 1000 * MEAN * (1 + ALL))
    c.polygon([tuple(lo), (hi[0], lo[1]), tuple(hi), (lo[0], hi[1])], fill=tint(BASE, 0.85), color=None)
    c.segment(f(0, 100), f(4, 100), color=GREY, width=1.3, dash="dashed")
    c.text(f(2.0, 100) + (0, 0.05), STRUT + "what the label said", pos="above", color="mutedtext")
    for k, (v, u) in enumerate((*((r, ONE) for r in RUNS), (MEAN, ALL))):
        x, ink = 0.5 + k, BASE if k == 3 else "ink"
        a, b = f(x, 1000 * v * (1 - u)), f(x, 1000 * v * (1 + u))
        c.segment(a, b, color=ink, width=2.4 if k == 3 else 1.4)
        for p in (a, b):
            c.segment((p[0] - 0.12, p[1]), (p[0] + 0.12, p[1]), color=ink, width=1.4)
        c.circle(f(x, 1000 * v), 0.13 if k == 3 else 0.1, n=26, fill=ink, color=ink)
        c.text((f(x, 0)[0], 0.55), STRUT + ("the mean" if k == 3 else f"run {k + 1}"), color=ink)
        c.text(f(x, 1000 * v) + (0.18, 0), STRUT + f"{v:.5f}", pos="right", color=ink)
    c.text((2.05, 5.4), STRUT + "concentration, mol/L", pos="right", color="mutedtext")
