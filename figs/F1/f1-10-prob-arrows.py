"""F1, Chapter 10, fig:wav-prob-arrows. Four waves of the same frequency as four arrows."""

from _f1_10 import HEAVY

from chb.figlib import WIDE, figure

ARROWS = ((2, 0), (0, 2), (-1, 0), (0, -3))
assert (sum(a for a, _ in ARROWS), sum(b for _, b in ARROWS)) == (1, -1)


@figure("f1-10-prob-arrows", size=(WIDE, 2.7), kind="graph",
        alt="A grid of squares with four arrows from one point. Arrow A goes two squares to the right, B two squares up, C one square to the left and D "
            "three squares down.")
def prob_arrows(c):
    for k in range(-4, 5):
        c.segment((k, -4), (k, 3), color="muted", width=0.35)
    for k in range(-4, 4):
        c.segment((-4, k), (4, k), color="muted", width=0.35)
    for (x, y), name, pos in zip(ARROWS, "ABCD", ("above", "right", "above", "right"), strict=True):
        c.arrow((0, 0), (x, y), width=HEAVY)
        c.text((x * 0.75, y * 0.75), name, pos=pos, gap=4)
    c.point((0, 0), r=2.6)
    c.view(-6.5, 6.5, -4.2, 3.2)
