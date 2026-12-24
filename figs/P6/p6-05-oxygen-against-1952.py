"""P6, Chapter 5, fig:stp-oxygen. The heat capacity of oxygen, computed and measured, with the doubt as bars."""

from _p6_05 import DOUBT, ENERGY, FULL, GREY, SEEN_O2, SMALL, graph, heat_of_o2, measured, page, words

from chb.figlib import figure


@figure("p6-05-oxygen-against-1952", size=(FULL, 3.0), kind="graph",
        alt="A line that begins at 3.501 at 200 kelvin and rises to 3.562 at 340. Three measured points at 243, 273 and 323 kelvin "
            "with bars of 0.15 percent; the line goes through all three bars. A dashed line marks 3.5.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.8, 1.3, 12.9, 6.9), (200, 345), (3.495, 3.565), [200, 220, 240, 260, 280, 300, 320, 340], [3.5, 3.52, 3.54, 3.56],
              "$T$ / K", "$C_p$ / $R$")
    c.segment(g(200, 3.5), g(345, 3.5), color=GREY, width=0.8, dash="dashed")
    g.curve(heat_of_o2, 200, 343, color=ENERGY, width=1.6)
    for t, v in SEEN_O2:
        d = DOUBT * v
        assert abs(heat_of_o2(t) - v) < d
        c.segment(g(t, v - d), g(t, v + d), width=1.0)
        for s in (-1, 1):
            x, y = g(t, v + s * d)
            c.segment((x - 0.1, y), (x + 0.1, y), width=1.0)
        measured(c, [g(t, v)])
        words(c, g(t, v)[0] - 0.22, g(t, v)[1] + 0.2, f"{v:.4f}", pos="left", size=SMALL)
    words(c, *g(212, 3.551), "computed from one wave number", pos="right", color=ENERGY)
    words(c, *g(212, 3.5445), "points: measured in 1952", pos="right")
    words(c, *g(343, 3.5046), r"$\frac72$, without the shaking", pos="left", size=SMALL, color=GREY)
