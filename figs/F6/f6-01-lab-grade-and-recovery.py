"""F6, Chapter 1, fig:fcm-lab-curve. Grade against recovery after three rounds of the lab, with invented counts of beans."""

from _f6_01 import GREY, SOURCE, figure, page, say

from chb.figlib import physics as ph

COUNTS = ((12, 10), (17, 28), (19, 51))
POINTS = [(big / 20, big / (big + small)) for big, small in COUNTS]
assert [(round(a, 2), round(b, 2)) for a, b in POINTS] == [(0.6, 0.55), (0.85, 0.38), (0.95, 0.27)]


@figure("f6-01-lab-grade-and-recovery", size=(4.5, 2.7), aspect="auto", kind="graph",
        alt="A graph with the recovery to the right and the grade upwards. Three points: round 1 at 0.60 and 0.55, round 2 at 0.85 and 0.38, round 3 at 0.95 and 0.27. The line falls to the right.")
def curve(c):
    page(c, 4.5, 2.7)
    f = ph.Frame(c, (0, 1), (0, 1), box=(1.2, 1.1, 10.7, 6.0))
    f.axes("", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], over=0.2)
    f.curve(tuple(zip(*POINTS, strict=True)), color=SOURCE, width=1.5)
    for k, (x, y) in enumerate(POINTS, 1):
        p = f(x, y)
        c.circle(p, 0.11, color=SOURCE, fill=SOURCE, width=0.5)
        say(c, p[0] + (0.2 if k < 3 else 0.0), p[1] + (0.25 if k < 3 else -0.45), f"round {k}", pos="right" if k < 3 else "center", color=SOURCE)
    say(c, 5.9, 0.28, "recovery: large ones on the saucer, divided by 20")
    say(c, 0.75, 6.55, "grade: large ones, divided by all on the saucer", pos="right")
    p = f(0.05, 0.1)
    say(c, p[0] + 0.1, p[1], "all numbers here are invented", pos="right", color=GREY)
