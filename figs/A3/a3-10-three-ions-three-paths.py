"""A3, Chapter 10: three ions three paths."""

from _a3_10 import ANALYTE, HEAVY, LIGHT, METAL, Graph, cross, lines, page, tint
from _a3_10_model import path
from chb.figlib import FULL, figure


@figure("a3-10-three-ions-three-paths", size=(FULL, 3.45), aspect="auto", kind="graph",
        alt="Two graphs against the number of swings, with the rods as grey bands above and below. In the upper one, left and "
            "right, the ion with 138 swings wider and wider and hits a rod after two swings. In the lower one, up and down, the ion "
            "with 250 drifts away and hits a rod after less than four swings. The ion with 195 trembles in both graphs and stays "
            "for all twelve swings.")
def three_ions_three_paths(c):
    page(c, FULL, 3.45)
    volts, swings = 507.2, 12
    ways = [(m, ink, dash, path(m, 0.160 * volts, volts, swings, start=0.05, n=40, phase=0.25)) for m, ink, dash in
            ((138.0662, LIGHT, "dashed"), (250.0, HEAVY, "dotted"), (195.0877, ANALYTE, "solid"))]
    for k, (y0, t) in enumerate(((5.05, "left or right"), (1.35, "up or down"))):
        g = Graph(c, (0, swings), (-1.25, 1.25), (1.3, y0, 9.4, 2.9), range(0, 13, 2) if k else [], [(-1, "rod"), (0, "0"), (1, "rod")], "swings of the voltage" if k else "", t)
        for s in (-1, 1):
            c.polygon([g(0, s), g(swings, s), g(swings, 1.25 * s), g(0, 1.25 * s)], fill=tint(METAL, 0.45), color=None, layer=0)
        for m, ink, dash, (ts, xs, ys) in ways:
            pts = [g(u, max(-1.05, min(1.05, v))) for u, v in zip(ts, ys if k else xs)]
            c.path(pts, color=ink, width=1.6 if dash == "solid" else 1.8, dash=dash)
            if max(map(abs, ys if k else xs)) >= 1:
                cross(c, *pts[-1], 0.14, ink)
    x = 10.95
    lines(c, x, 7.5, ["138: too light,", "hits on the side"], LIGHT, "right")
    lines(c, x, 6.2, ["195 stays"], ANALYTE, "right")
    lines(c, x, 3.75, ["250: too heavy,", "hits above", "or below"], HEAVY, "right")
    lines(c, x, 2.1, ["195 stays"], ANALYTE, "right")
