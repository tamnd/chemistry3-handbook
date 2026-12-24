"""F7, Chapter 1, fig:kal-wheels. Four wheels: five straight spokes, five bent ones, five pairs, and six spokes with five bolts."""

from _f7 import page
from _f7_01 import DARK, polar, wheel

from chb.figlib import FULL, figure

R = 1.4


@figure("f7-01-problem-hubcaps", size=(FULL, 1.7), kind="drawing",
        alt="Four wheels. A has five straight spokes. B has five spokes that are all bent the same way. C has ten straight spokes in five narrow pairs. D has six straight spokes and five bolts on a small circle in the middle, and one of the bolts lies on the line of a spoke.")
def wheels(c):
    page(c, FULL, 1.7)
    for k, name in enumerate("ABCD"):
        at = (1.75 + 3.33 * k, 2.6)
        wheel(c, at, R, 0.3 if name == "D" else 0.16)
        ways = {"A": [90 + 72 * j for j in range(5)], "B": [90 + 72 * j for j in range(5)],
                "C": [90 + 72 * j + s for j in range(5) for s in (-13, 13)], "D": [90 + 60 * j for j in range(6)]}[name]
        for a in ways:
            if name == "B":
                pts = [polar(R * s, a + 42 * s, at) for s in (0.16, 0.35, 0.55, 0.75, 0.97)]
                c.path(pts, color=DARK, width=4.5)
            else:
                inner = 0.3 if name == "D" else 0.16
                c.segment(polar(R * inner, a, at), polar(R * 0.97, a, at), color=DARK, width=2.6 if name == "C" else 4.5)
        for a in [90 + 72 * j for j in range(5)] if name == "D" else []:
            c.circle(polar(R * 0.19, a, at), 0.065, color=None, fill=DARK)
        c.text((at[0], 0.4), name)
