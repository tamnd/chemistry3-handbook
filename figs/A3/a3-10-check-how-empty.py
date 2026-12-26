"""A3, Chapter 10: check how empty."""

from _a3_10 import ANALYTE, GREY, INK, Graph, page, words
from _a3_10_model import mean_way
from chb.figlib import FULL, figure


@figure("a3-10-check-how-empty", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The line of the mean way against the pressure, with three marked points. P is at 10 pascal, Q at a tenth of a pascal, "
            "and R at a thousandth of a pascal. Dashed lines mark a metre and a centimetre.")
def check_how_empty(c):
    page(c, FULL, 2.6)
    g = Graph(c, (1e-4, 1e3), (1e-5, 1e2), (1.9, 1.35, 10.9, 4.3), [(10.0**k, f"$10^{{{k}}}$") for k in range(-4, 4)],
              [(1e-4, "0.1 mm"), (1e-2, "1 cm"), (1, "1 m"), (100, "100 m")], "pressure, Pa", "mean way", logx=True, logy=True)
    for v in (1, 1e-2):
        c.segment(g(1e-4, v), g(1e3, v), color=GREY, width=0.9, dash="dashed")
    c.segment(g(1e-4, mean_way(1e-4)), g(5e2, mean_way(5e2)), color=ANALYTE, width=1.6)
    for p, t in ((10, "P"), (0.1, "Q"), (1e-3, "R")):
        x, y = g(p, mean_way(p))
        c.circle((x, y), 0.12, fill="white", color=INK, width=1.4, layer=3)
        words(c, x + 0.3, y + 0.28, t)
