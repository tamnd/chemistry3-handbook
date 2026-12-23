"""Q1, Chapter 12, fig:huc-alpha-and-beta. Two separate atoms at alpha, and the two levels of the pair."""

from _q1_12 import FULL, GAIN, KINETIC, MINUS, PLUS, chain, dumbbell, electron, lines, np, page, solve

from chb.figlib import figure


@figure("q1-12-alpha-and-beta", size=(FULL, 2.7), kind="energy-profile",
        alt="On the left one line for a single atom at the height alpha with one electron, on the right the same. In the middle two lines: the lower one, alpha plus "
            "beta, has two electrons, the upper one, alpha minus beta, is empty. Arrows show that both are at the same distance from alpha. In the lower one the "
            "functions of the two atoms have equal signs, in the upper one opposite signs.")
def pair(c):
    page(c, FULL, 2.7)
    assert np.allclose(solve(2, chain(2))[0], (1, -1))
    y, d, w = 3.55, 1.75, 1.0
    c.segment((1.0, y), (12.4, y), color="muted", width=0.7, dash="dashed")
    for x in (2.3, 11.1):
        c.segment((x - w, y), (x + w, y), width=2.2)
        electron(c, x, y, x < 5, h=0.62)
    for s in (1, -1):
        v = y - s * d
        c.segment((6.7 - w, v), (6.7 + w, v), color="ink" if s > 0 else "#6B7280", width=2.2 if s > 0 else 1.3)
        for a, b in ((3.3, 5.7), (10.1, 7.7)):
            c.segment((a, y), (b, v), color="muted", width=0.6, dash="dotted")
        x = 8.75
        dumbbell(c, x, v, h=0.42, w=0.2, value=1)
        dumbbell(c, x + 0.42, v, h=0.42, w=0.2, value=s)
    electron(c, 6.45, y - d, True, h=0.62)
    electron(c, 6.95, y - d, False, h=0.62)
    c.arrow((6.7, y - 0.05), (6.7, y - d + 0.42), color=GAIN)
    c.arrow((6.7, y + 0.05), (6.7, y + d - 0.1), color=KINETIC)
    c.label((6.8, y - 0.62), r"|\beta|", pos="right", color=GAIN)
    c.label((6.8, y + 0.85), r"|\beta|", pos="right", color=KINETIC)
    c.label((0.95, y), r"\alpha", pos="left")
    c.label((5.6, y + d), r"\alpha - \beta", pos="left")
    c.label((5.6, y - d), r"\alpha + \beta", pos="left")
    lines(c, 2.3, 0.75, "one atom")
    lines(c, 6.7, 0.75, "side by side")
    lines(c, 11.1, 0.75, "one atom")
    assert PLUS != MINUS
