"""A3, Chapter 10: mean way against pressure."""

from _a3_10 import ANALYTE, GREY, Graph, lines, page, words
from _a3_10_model import mean_way
from chb.figlib import FULL, figure


@figure("a3-10-mean-way-against-pressure", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph with steps of ten on both axes. The mean way falls on a straight line, from 58 metres at a ten-thousandth of a "
            "pascal to 58 nanometres in air. A dashed line marks one metre. It meets the line near 0.006 pascal.")
def mean_way_against_pressure(c):
    page(c, FULL, 2.9)
    g = Graph(c, (1e-4, 1e6), (1e-8, 1e3), (1.9, 1.35, 10.9, 5.1), [(10.0**k, f"$10^{{{k}}}$") for k in (-4, -2, 0, 2, 4, 6)],
              [(1e-8, "10 nm"), (1e-6, "1 µm"), (1e-3, "1 mm"), (1, "1 m"), (1e3, "1 km")], "pressure, Pa", "mean way", logx=True, logy=True)
    c.segment(g(1e-4, 1), g(1e6, 1), color=GREY, width=1.0, dash="dashed")
    words(c, g(1.2e5, 1)[0], g(1, 1)[1] + 0.25, "a tube of 1 m", "mutedtext")
    c.segment(g(1e-4, mean_way(1e-4)), g(5.5e5, mean_way(5.5e5)), color=ANALYTE, width=1.8)
    for p, t, pos, dx, dy in ((1e5, ["air of the room", "58 nm"], "right", -0.3, 0.85), (1e-3, ["an analyser", "5.8 m"], "right", 0.3, 0.75), (0.1, ["a cell with gas", "5.8 cm"], "left", -0.25, -0.2)):
        x, y = g(p, mean_way(p))
        c.circle((x, y), 0.1, fill=ANALYTE, color=ANALYTE, layer=3)
        lines(c, x + dx, y + dy, t, pos=pos)
