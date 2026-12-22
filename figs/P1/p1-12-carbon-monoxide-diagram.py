"""P1, Chapter 12, fig:mag-carbon-monoxide-diagram. The levels of CO that come from 2p: unequal partners."""

from _p1_12 import DOWN, UP, level

from chb.figlib import FULL, figure

CARBON, OXYGEN = 0.75, -0.55               # the levels of the atoms; the distances are not to scale
PI, SIGMA, PI_STAR, SIGMA_STAR = -1.85, -1.1, 1.85, 2.95


@figure("p1-12-carbon-monoxide-diagram", size=(FULL, 3.0), kind="energy-profile",
        alt="A level diagram of carbon monoxide. On the left the 2p levels of carbon with two electrons, on the right the 2p "
            "levels of oxygen, lower, with four. In the middle two pi levels and a sigma level are full with six electrons. "
            "Two pi star levels and a sigma star level above are empty.")
def carbon_monoxide(c):
    c.fixed = 1.0
    for i, arrows in enumerate(("u", "u", "")):
        level(c, -4.4 + 0.7 * i, CARBON, 0.27, arrows=arrows, size=0.45)
    for i, arrows in enumerate(("ud", "u", "u")):
        level(c, 3.0 + 0.7 * i, OXYGEN, 0.27, arrows=arrows, size=0.45)
    for q in (PI, SIGMA, PI_STAR, SIGMA_STAR):
        wide = 0.7 if q in (PI, PI_STAR) else 0.34
        c.segment((-2.68, CARBON), (-wide, q), color="muted", width=0.6, dash="dashed")
        c.segment((2.68, OXYGEN), (wide, q), color="muted", width=0.6, dash="dashed")
    for x in (-0.36, 0.36):
        level(c, x, PI, 0.28, DOWN, "ud", 0.45)
        level(c, x, PI_STAR, 0.28, UP)
    level(c, 0, SIGMA, 0.28, DOWN, "ud", 0.45)
    level(c, 0, SIGMA_STAR, 0.28, UP)
    c.label((0, PI - 0.28), r"\pi", pos="below", gap=1, color=DOWN)
    c.label((0, SIGMA + 0.26), r"\sigma", pos="above", gap=1, color=DOWN)
    c.label((0, PI_STAR + 0.1), r"\pi^*", pos="above", gap=1, color=UP)
    c.label((0, SIGMA_STAR + 0.1), r"\sigma^*", pos="above", gap=1, color=UP)
    c.label((-3.7, CARBON - 0.35), r"2\mathrm{p}\ \text{of}\ \mathrm{C}", pos="below", gap=1)
    c.label((3.7, OXYGEN - 0.35), r"2\mathrm{p}\ \text{of}\ \mathrm{O}", pos="below", gap=1)
    c.arrow((-5.9, -2.4), (-5.9, 3.0), width=0.9)
    c.text((-5.9, 3.0), "energy", pos="above", gap=2)
