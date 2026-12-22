"""F3, Chapter 13, fig:con-seven-values. Seven values of the Avogadro constant, their mean with votes, and the number that was fixed."""

from _f3_13 import FIXED, OTHER, READ, SEVEN, SEVEN_MEAN, SEVEN_U, tint

from chb.figlib import BACK, FULL, figure


@figure("f3-13-seven-values", size=(FULL, 2.8), kind="graph",
        alt="Seven points with bars of one standard uncertainty, from 0.52 to 1.48 on an axis of the digits after 6.02214. Three come from balls and "
            "four from balances. A narrow band at 0.752 is their mean with votes, and a line at 0.76 is the number that was fixed. The "
            "bars of 2017 of the balls and of the newer balance in the USA do not reach the band.")
def seven_values(c):
    def x(v):
        return 4.7 + 5.0 * v

    top = 5.1
    c.polygon([(x(SEVEN_MEAN - SEVEN_U), 0), (x(SEVEN_MEAN + SEVEN_U), 0), (x(SEVEN_MEAN + SEVEN_U), top), (x(SEVEN_MEAN - SEVEN_U), top)],
              fill=tint("#475569", 0.72), color="none", width=0, layer=BACK)
    c.segment((x(0.76), 0), (x(0.76), top), color=FIXED, width=1.0)
    c.segment((x(0), 0), (x(1.84), 0), width=0.8)
    for k in range(9):
        v = 0.2 * k
        c.segment((x(v), 0), (x(v), -0.1), width=0.6)
        c.label((x(v), -0.1), f"{v:.1f}", pos="below", size="footnotesize", tick=True)
    c.text((x(0.8), -0.95), "digits after 6.02214; 0.76 means 6.02214076", pos="center")
    for i, (name, road, v, u) in enumerate(SEVEN):
        y, colour = 4.7 - 0.7 * i, READ if road == "ball" else OTHER
        c.text((0, y), name, pos="right", gap=0, color=colour)
        c.segment((x(v - u), y), (x(v + u), y), color=colour, width=1.7)
        for e in (v - u, v + u):
            c.segment((x(e), y - 0.12), (x(e), y + 0.12), color=colour, width=0.9)
        c.point((x(v), y), color=colour, r=2.6)
    c.text((x(0.76) + 0.12, top + 0.25), "fixed: 0.76", pos="right", gap=0, color=FIXED)
    c.text((x(0.70), top + 0.25), "mean: 0.752(35)", pos="left", gap=0)
