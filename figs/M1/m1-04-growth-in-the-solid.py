"""M1, Chapter 4, fig:stg-growth-in-the-solid. The measured number averages of PEF in the hot solid at three temperatures."""

from _m1_04 import SOLID, dot, graph, page, words

from chb.figlib import FULL, figure

LOOK = {205: ("series5", "circle", "solid"), 200: ("series2", "square", "dashed"), 190: ("series1", "triangle", "dotted")}


@figure("m1-04-growth-in-the-solid", size=(FULL, 3.1), kind="graph",
        alt="The number average in grams per mole, from 4000 to 14,000, against the time from 0 to 5 hours. Three series of five dots start at 5152. At 205 degrees Celsius they rise to 13,103, at 200 to 10,967 and at "
            "190 to 8024. Each one rises fast in the first hour and slower later.")
def solid(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 5), (4000, 14000), (1.6, 1.25, 11.6, 7.0), range(6), range(4000, 14001, 2000), "time in the hot solid, h", r"$M_\mathrm{n}$, g/mol",
              yl=["4000", "6000", "8000", "10{,}000", "12{,}000", "14{,}000"])
    for t, (colour, kind, dash) in LOOK.items():
        pts = [f(h, m) for h, m in SOLID[t]]
        c.path(pts, color=colour, width=1.0, dash=dash)
        for p in pts[1:]:
            dot(c, p, kind, colour, 0.1)
        words(c, *pts[-1], f"{t} °C", colour, pos="right", gap=8)
    dot(c, f(0, 5152), "circle", "ink", 0.1)
    words(c, 11.5, 1.6, "measured", "mutedtext", pos="left")
