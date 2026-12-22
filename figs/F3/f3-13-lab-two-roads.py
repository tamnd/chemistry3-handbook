"""F3, Chapter 13, fig:con-lab-two-roads. The simulated lab: the volume from the width and from the water, and the one of the program."""

from _f3_13d import TRUE_V, V_BALL, V_BALL_U, W_MEAN, W_U
from _f3_13 import FIXED, OTHER, READ

from chb.figlib import FULL, figure


@figure("f3-13-lab-two-roads", size=(FULL, 1.6), kind="graph",
        alt="Two points with bars on an axis in cubic centimetres. From the width: 15.3, bar 0.16. From the water: 14.8, bar 0.3. A line at 14.7 is the volume of "
            "the program. The bar of the water reaches the line, and the shorter bar of the width does not.")
def lab_two_roads(c):
    def x(v):
        return 3.9 + 5.0 * (v - 14.2)

    c.segment((x(14.2), 0), (x(15.8), 0), width=0.8)
    for k in range(5):
        v = 14.2 + 0.4 * k
        c.segment((x(v), 0), (x(v), -0.1), width=0.6)
        c.label((x(v), -0.1), f"{v:.1f}", pos="below", size="footnotesize", tick=True)
    c.text((x(15.0), -0.95), "volume of the ball in cubic centimetres", pos="center")
    c.segment((x(TRUE_V), 0), (x(TRUE_V), 2.0), color=FIXED, width=1.0)
    c.text((x(TRUE_V), 2.25), "the program: 14.7", pos="center", color=FIXED)
    for y, name, v, u, colour in ((1.4, "from the width", V_BALL, V_BALL_U, READ), (0.6, "from the water", W_MEAN, W_U, OTHER)):
        c.text((0.2, y), name, pos="right", gap=0, color=colour)
        c.segment((x(v - u), y), (x(v + u), y), color=colour, width=1.7)
        for e in (v - u, v + u):
            c.segment((x(e), y - 0.12), (x(e), y + 0.12), color=colour, width=0.9)
        c.point((x(v), y), color=colour, r=2.6)
