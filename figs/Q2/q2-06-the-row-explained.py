"""Q2, Chapter 6, fig:ens-the-row. The misfit of ethane with three treatments of its twist: a spring, the mixing rule, the levels in the true curve."""

from _q2_06 import FULL, GREY, HYBRID, SHAKE, SMALL, TURN, figure, graph, num, page, rect, solid, words
from _q2_06_gases import WELL, climb

H = 3.0
S = climb("ethane")
REST = S["S"] - num.shake(289) - S["book"]
BARS = (("a spring", "of 289 cm$^{-1}$", num.shake(289), SHAKE), ("the mixing", "rule", num.mixed(289), HYBRID), ("levels in the", "true curve", WELL, TURN))
assert [f"{REST + v:+.2f}" for *_, v, _ in BARS] == ["-0.75", "-0.73", "-0.02"], [REST + v for *_, v, _ in BARS]


@figure("q2-06-the-row-explained", size=(FULL, H), kind="graph",
        alt="Three bars for our sum for ethane minus the table, in joules per kelvin and mole. With the twist as a spring of 289 per centimetre minus 0.75. With the mixing rule minus 0.73. With the levels in the true curve minus 0.02. "
            "Beside the bars an ethane molecule with an arrow that turns one end.")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.9, 9.0, 6.5), (0, 3), (-1, 0.2), [], [-1, -0.8, -0.6, -0.4, -0.2, 0, 0.2], "", "our sum minus the table, in J/(mol K)")
    c.segment(g(0, 0), g(3, 0), width=1.2)
    for i, (one, two, v, color) in enumerate(BARS):
        v = REST + v
        a, b = g(i + 0.25, 0), g(i + 0.75, v)
        rect(c, a[0], b[1], b[0], a[1], color=color, fill=color, k=0.7, width=0.8)
        words(c, (a[0] + b[0]) / 2, b[1] - 0.27, f"{v:+.2f}".replace("-", "$-$"), size=SMALL, color=color)
        words(c, (a[0] + b[0]) / 2, 1.5, [one, two], size=SMALL, color=color, step=0.38)
    solid(c, "ethane", 11.2, 4.4, scale=0.75, turn=12, tilt=10)
    words(c, 11.2, 2.75, "one end turns", size=SMALL)
    words(c, 11.2, 2.37, "against the other", size=SMALL)
    words(c, 6.73, 0.45, "ethane at 298.15 K and 1 bar, from measured constants and bands", size=SMALL, color=GREY)
