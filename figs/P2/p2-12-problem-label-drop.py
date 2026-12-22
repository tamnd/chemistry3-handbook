"""P2, Chapter 12, fig:cor-problem-label-drop. Half a drop on iron with numbers and no words, for a problem."""

from _p2_12 import IRON, WATER, crumbs, plate

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them
W, H = 8.2, 2.9


def number(c, p, n, to=None):
    if to:
        c.segment(p, to, color="ink", width=0.5)
    c.circle(p, 0.27, width=0.7, fill="white")
    c.text(p, str(n), size="footnotesize")


@figure("p2-12-problem-label-drop", size=(WIDE, 2.4), kind="mechanism",
        alt="The right half of a drop on iron, with six numbers and no words. 1 points to a hollow in the metal at the left. "
            "2 is at a ball with two plus above the hollow. 3 points to a heap of brown crumbs half way. 4 is at two red "
            "balls that come in at the rim. 5 is in the metal. 6 is in the liquid.")
def half(c):
    top = [(W * i / 60, H * (1 - (i / 60) ** 2) ** 0.7) for i in range(61)]
    c.path([(0, 0), *top], closed=True, color=None, fill=tint(WATER, 0.72), layer=BACK)
    c.path(top, color=WATER, width=1.3)
    plate(c, 0, -1.6, 9.8, 0, IRON, 0.6, width=0)
    pit = [(1.6 * i / 20, -0.55 * (1 - (i / 20) ** 2)) for i in range(21)]
    c.path([(0, 0.02), *pit], closed=True, color=None, fill=tint(WATER, 0.72))
    c.path(pit, width=0.9)
    c.segment((1.6, 0), (9.8, 0), width=0.9)
    c.segment((0, -1.6), (0, H), color="muted", width=0.7, dash="dashed")
    c.circle((1.0, 0.75), 0.36, width=0.7, fill="#D9A88F")
    c.text((1.0, 0.75), "2+", size="footnotesize")
    c.arrow((1.5, 0.95), (2.6, 1.15), color="muted", width=1.0)
    crumbs(c, 3.6, 5.4, 0, 0.6, n=100, seed=8)
    for d in (-0.2, 0.2):
        c.circle((8.0 + d, 1.75), 0.23, width=0.6, fill=el.colour("O"))
    c.arrow((7.85, 1.4), (7.4, 0.12), color="muted", width=1.0)
    number(c, (0.6, -1.1), 1, (0.6, -0.5))
    number(c, (1.0, 1.65), 2, (1.0, 1.12))
    number(c, (4.5, 1.35), 3, (4.5, 0.5))
    number(c, (8.9, 1.75), 4, (8.45, 1.75))
    number(c, (4.5, -0.85), 5)
    number(c, (2.9, 2.0), 6)
