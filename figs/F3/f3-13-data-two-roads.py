"""F3, Chapter 13, fig:con-data-two-roads. The balls by themselves and the balances by themselves, before and after widening."""

from _f3_13 import FIXED, OTHER, READ
from _f3_13d import B_MEAN, B_RB, B_U, K_MEAN, K_RB, K_U

from chb.figlib import FULL, figure


@figure("f3-13-data-two-roads", size=(FULL, 1.75), kind="graph",
        alt="Two points on an axis of the digits after 6.02214. The balls together: 0.621, bar 0.056, widened 0.091. The balances together: 0.835, bar 0.045, widened "
            "0.072. The line of the fixed number at 0.76 lies between the two and outside of all bars but the widened one of the balances, whose end is near it.")
def data_two_roads(c):
    def x(v):
        return 3.9 + 18.0 * (v - 0.5)

    c.segment((x(0.5), 0), (x(0.95), 0), width=0.8)
    for k in range(5):
        v = 0.5 + 0.1 * k
        c.segment((x(v), 0), (x(v), -0.1), width=0.6)
        c.label((x(v), -0.1), f"{v:.1f}", pos="below", size="footnotesize", tick=True)
    c.text((x(0.72), -0.95), "digits after 6.02214", pos="center")
    c.segment((x(0.76), 0), (x(0.76), 2.2), color=FIXED, width=1.0)
    c.text((x(0.76), 2.45), "fixed: 0.76", pos="center", color=FIXED)
    for y, name, v, u, rb, colour in ((1.55, "three balls", B_MEAN, B_U, B_RB, READ), (0.65, "four balances", K_MEAN, K_U, K_RB, OTHER)):
        c.text((0.2, y), name, pos="right", gap=0, color=colour)
        c.segment((x(v - u * rb), y), (x(v + u * rb), y), color=colour, width=0.7)
        for e in (v - u * rb, v + u * rb):
            c.segment((x(e), y - 0.14), (x(e), y + 0.14), color=colour, width=0.7)
        c.segment((x(v - u), y), (x(v + u), y), color=colour, width=3.0)
        c.point((x(v), y), color=colour, r=3.0)
