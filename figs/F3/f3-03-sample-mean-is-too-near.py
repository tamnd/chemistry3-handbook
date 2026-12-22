"""F3, Chapter 3, fig:sca-sample-mean-is-too-near. The sum of the squares is smallest about the mean of the sample."""

from _f3_03 import FIVE, MEAN, READ, M, percent

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def total(a):
    return sum((v - a) ** 2 for v in FIVE)


assert total(69) == 18 and abs(total(M) - 25.7) < 0.05 and min(total(60 + k / 100) for k in range(2000)) == 18


@figure("f3-03-sample-mean-is-too-near", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A curve like a bowl. Across is the value from which the distances are measured, up is the sum of the five "
            "squares. The lowest point is at the mean of the five results, 0.069 percent, with the sum 18. At the mean "
            "of all 100 results, 0.0678 percent, the sum is 25.7.")
def too_near(c):
    f = ph.Frame(c, (65.5, 72.5), (0, 60))
    ticks = [66, 67, 68, 69, 70, 71, 72]
    f.axes("a", "", r"\%", "", xticks=ticks, xticklabels=[percent(t) for t in ticks], yticks=[0, 20, 40, 60],
           grid=False, over=(0.12, 2))
    c.text(f(65.6, 61), "sum of the five squares", pos="right", gap=0)
    f.curve(total, 66.3, 71.7, color="ink")
    for a, words in ((69, "mean of the five: 18"), (M, "mean of all 100: 25.7")):
        c.path([f(a, 0), f(a, total(a))], color=MEAN, width=0.8, dash="dashed" if a == M else "solid")
        c.point(f(a, total(a)), color=MEAN, r=2.4)
    c.text(f(69.25, 13.5), "mean of the five: 18", pos="right", gap=0, color=MEAN)
    c.text(f(M - 0.12, 20), "mean of all 100:", pos="left", gap=0, color=MEAN)
    c.text(f(M - 0.12, 14.5), "25.7", pos="left", gap=0, color=MEAN)
    for k, v in enumerate(FIVE):
        c.point(f(v, 2.2 if k != 3 else 5.4), color=READ, r=2.0)
