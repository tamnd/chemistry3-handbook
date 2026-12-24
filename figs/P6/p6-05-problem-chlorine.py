"""P6, Chapter 5, fig:stp-chlorine-hot. The heat capacity of chlorine: the ladder, and the table."""

from _p6_05 import ENERGY, FULL, GREY, MARK, R, SMALL, STORE, THETA_V, graph, page, shaking, words

from chb.figlib import figure

# J/(K mol), janaf1998, chlorine, ideal gas (Cl-073); the table was computed from the spectrum too
TABLE = ((200, 31.720), (298.15, 33.949), (400, 35.296), (500, 36.064), (600, 36.546), (700, 36.872), (800, 37.109), (900, 37.291),
         (1000, 37.438))


@figure("p6-05-problem-chlorine", size=(FULL, 2.9), kind="graph",
        alt="The line of the ladder rises from 3.8 at 200 kelvin and comes near 4.5. The rings of the table lie on it at 200 "
            "kelvin and more and more above it; at 1000 kelvin they are 0.054 R higher, at 4.503.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.6, 1.3, 12.9, 6.6), (150, 1050), (3.7, 4.6), [200, 400, 600, 800, 1000], [3.8, 4.0, 4.2, 4.4, 4.6], "$T$ / K", "$C_p$ / $R$")
    c.segment(g(150, 4.5), g(1050, 4.5), color=GREY, width=0.8, dash="dashed")
    g.curve(lambda t: 3.5 + shaking(THETA_V["Cl2"], t), 170, 1050, color=ENERGY, width=1.6)
    for t, v in TABLE:
        c.circle(g(t, v / R), 0.085, color=STORE, fill="white", width=1.2, layer=MARK)
    assert round(TABLE[-1][1] / R, 3) == 4.503 and round(3.5 + shaking(THETA_V["Cl2"], 1000), 3) == 4.449
    words(c, *g(160, 4.545), r"$\frac92$, the top of the ladder", pos="right", size=SMALL, color=GREY)
    words(c, *g(640, 4.24), "line: equal steps", pos="right", color=ENERGY)
    words(c, *g(640, 4.13), "rings: the table", pos="right", color=STORE)
    c.segment(g(1000, 4.449), g(1000, 4.31), color=GREY, width=0.5)
    words(c, *g(1040, 4.285), "0.054 apart", pos="left", size=SMALL, color=GREY)
