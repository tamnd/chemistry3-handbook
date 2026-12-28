"""T6, Chapter 7, summary. From the question to the answer in five steps."""

from _t6 import REAL, TANK, page, panel, plot, says, words
from _t6_07 import DYE, E_PULSE, F_PULSE, FULL, TIME, clock, figure

H = 2.6


@figure("t6-07-summary-ask-the-vessel", size=(FULL, H), kind="story",
        alt="Five cards with arrows between them. One: a drop of tracer goes in at zero. Two: the outlet is measured until it is clear, a hill c of t. Three: divided by its area it is E of t. Four: three numbers are read, the share found, the mean and the spread. Five: compare the mean with the space time, and the form with the known faces.")
def way(c):
    page(c, FULL, H)
    texts = (["put in", "a pulse"], ["measure", "to the end"], ["divide by", "the area"], ["found,", r"$\bar t$, $\sigma$"], ["compare", "with $\\tau$"])
    for k, t in enumerate(texts):
        x = 0.1 + 2.68 * k
        panel(c, x, 1.0, x + 2.45, 6.0)
        words(c, x + 1.22, 5.6, str(k + 1), colour="mutedtext")
        if k < 4:
            c.arrow((x + 2.38, 3.7), (x + 2.8, 3.7), color="ink", width=1.8)
        for i, s in enumerate(t):
            words(c, x + 1.22, 1.95 - 0.45 * i, s)
        if k == 0:
            c.circle((x + 1.22, 4.6), 0.17, fill=DYE, color=DYE)
            c.arrow((x + 1.22, 4.35), (x + 1.22, 3.6), color=DYE, width=1.4)
            for y in (3.0, 3.5):
                c.segment((x + 0.4, y), (x + 2.05, y), color=TANK, width=1.4)
        elif k in (1, 2):
            at = plot(c, (x + 0.35, 2.8, x + 2.0, 4.6), (0, 9.5), (0, 0.28), (), ())
            pts = [at(a, b) for a, b in zip(TIME, E_PULSE, strict=True)]
            c.path(pts, closed=k == 2, color=REAL, width=1.8, fill="#D9DDE2" if k == 2 else None)
            words(c, *at(6.4, 0.24), "$c$" if k == 1 else "$E$", colour="mutedtext")
        elif k == 3:
            at = plot(c, (x + 0.35, 2.8, x + 2.0, 4.6), (0, 9.5), (0, 1.1), (), ())
            c.path([at(a, b) for a, b in zip(TIME, F_PULSE, strict=True)], color=REAL, width=1.8)
            words(c, *at(6.8, 0.6), "$F$", colour="mutedtext")
        else:
            clock(c, x + 0.7, 3.7, r=0.45, turn=0.5)
            clock(c, x + 1.78, 3.7, r=0.45, turn=0.36, colour=DYE)
    says(c, 13.3, 0.45, "drawn")
