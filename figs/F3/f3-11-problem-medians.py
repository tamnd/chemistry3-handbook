"""F3, Chapter 11, fig:man-problem-medians. The means of the twelve laboratories for the iodine in the cat food."""

from _f3_11 import IN, KNOWN, OUT, mean, median, near, trial

from chb.figlib import FULL, figure

CATS = {k: mean(v) for k, v in trial("data/F3/nist-iodine-2016/extract/iodine.csv", "cat-food").items()}


@figure("f3-11-problem-medians", size=(FULL, 1.5), kind="graph",
        alt="An axis from 0 to 5 with eleven dots: one at 0.7 and ten between 2.8 and 4.1. After a cut in the axis one more dot stands at 30.5. A green "
            "line marks 3.23.")
def problem_medians(c):
    v = sorted(CATS.values())
    assert len(v) == 12 and near(mean(v), 5.5, 1) and near(median(v), 3.48, 2) and near(mean(v[1:-1]), 3.52, 2) and near(v[-1], 30.51, 2)

    def x(m):
        return 1.02 * m if m < 6 else 5.95
    c.segment((x(0), 0), (x(5.3), 0), width=0.6)
    c.segment((5.6, 0), (6.3, 0), width=0.6)
    for a in (x(5.3), 5.6):
        c.segment((a - 0.04, -0.09), (a + 0.04, 0.09), width=0.8)
    for t in range(6):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.tick((5.95, 0))
    c.label((5.95, 0), "30.5", pos="below", size="footnotesize", tick=True, gap=3)
    c.segment((x(3.23), 0), (x(3.23), 0.85), color=KNOWN, width=1.2)
    c.text((x(3.23), 0.85), "NIST, 3.23", pos="above", color=KNOWN)
    last, level = -1.0, 0
    for m in v:
        level = level + 1 if x(m) - last < 0.11 else 0
        last = x(m)
        c.point((x(m), 0.17 + 0.17 * level), color=OUT if m in (v[0], v[-1]) else IN, r=2.8)
    c.text((3.1, -0.45), "mean of one laboratory, iodine in mg per kg", pos="center")
