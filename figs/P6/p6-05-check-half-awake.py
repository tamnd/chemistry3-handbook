"""P6, Chapter 5, fig:stp-check-half. Check question: the heat of the shaking of three gases without their names."""

from _p6_05 import FULL, GREY, SMALL, STORE, THETA_V, graph, page, shaking, words

from chb.figlib import figure


@figure("p6-05-check-half-awake", size=(FULL, 2.9), kind="graph",
        alt="Three rising curves a, b and c against the temperature from 0 to 1200 kelvin. Curve a crosses the dashed line of one "
            "half at about 100 kelvin, curve b at about 270 and curve c at about 750.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.3, 12.9, 6.6), (0, 1200), (0, 1.12), [0, 200, 400, 600, 800, 1000, 1200], [0, 0.5, 1], "$T$ / K",
              r"$C_\mathrm{vib}\,/\,R$")
    c.segment(g(0, 0.5), g(1200, 0.5), color=GREY, width=0.9, dash="dashed")
    for name, m, half, x, y in (("a", "I2", 103, 60, 0.62), ("b", "Cl2", 268, 230, 0.62), ("c", "O2", 751, 730, 0.62)):
        th = THETA_V[m]
        assert abs(shaking(th, half) - 0.5) < 0.004
        g.curve(lambda t, th=th: shaking(th, t), 4, 1200, color=STORE, width=1.7)
        words(c, *g(x, y), name)
    words(c, *g(1190, 0.45), "one half", pos="left", size=SMALL, color=GREY)
