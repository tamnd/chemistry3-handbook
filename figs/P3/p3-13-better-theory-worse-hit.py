"""P3, Chapter 13, fig:sqz-better-theory-worse-hit. Two computed shares and the measured one."""

from _p3_13 import ATM, GOLD, HOT, PLUM, ROSE, dot, page, share, words

from chb.figlib import FULL, figure

COLOURS = "real"
IDEAL, REAL = 100 * share(HOT, 100 * ATM), 100 * share(HOT, 100 * ATM, True)
assert round(IDEAL, 1) == 16.2 and round(REAL, 1) == 16.9


@figure("p3-13-better-theory-worse-hit", size=(FULL, 2.1), kind="graph",
        alt="A line from 15.5 to 17.5 percent of ammonia. Ideal gases stand at 16.2, the measured point of 1923 at 16.35, and "
            "real gases at 16.9. The better theory is farther from the measured point.")
def better_theory_worse_hit(c):
    page(c, FULL, 2.1)
    def at(v):
        return 1.0 + 5.7 * (v - 15.5)


    c.arrow((0.7, 1.4), (13.0, 1.4), width=1.0)
    for k in range(5):
        c.segment((at(15.5 + k / 2), 1.3), (at(15.5 + k / 2), 1.5), width=0.9)
        words(c, (at(15.5 + k / 2), 1.3), f"{15.5 + k / 2:.1f}", pos="below", gap=2)
    words(c, (13.0, 0.45), "percent of ammonia", pos="left", color="mutedtext", gap=0)
    c.segment((at(16.35), 1.4), (at(16.35), 4.5), color=ROSE, width=1.6)
    words(c, (at(16.35), 4.5), "the tube of 1923: 16.35", pos="above", color=ROSE, gap=2)
    for v, y, t, pos, colour in ((IDEAL, 2.3, "ideal gases: 16.2", "left", GOLD), (REAL, 3.4, "real gases: 16.9", "right", PLUM)):
        c.segment((at(v), 1.4), (at(v), y), color=colour, width=0.8, dash="dashed")
        c.arrow((at(16.35), y), (at(v), y), color=colour, width=1.3)
        dot(c, (at(v), y), colour, r=0.12)
        words(c, (at(v), y), t, pos=pos, color=colour, gap=7)
