"""S15, Chapter 11, fig:bur-three-runs. A trial and three runs on one line. The readings are invented."""

from statistics import mean

from _s15 import MARK, page
from _s15_11 import words

from chb.figlib import FULL, figure, tint

TRIAL, RUNS = 18.10, (17.50, 17.45, 17.55)
assert f"{mean(RUNS):.2f}" == "17.50"


@figure("s15-11-three-runs", size=(FULL, 1.9), kind="graph",
        alt="A line with the volume from 17.3 to 18.2 mL. Three full dots with the numbers 1, 2 and 3 lie close together at 17.50, 17.45 and 17.55 mL, and an arrow marks their mean, 17.50 mL. A hollow dot, the trial, lies far to the right at 18.10 mL.")
def f(c):
    page(c, FULL, 1.9)

    def at(v):
        return 0.9 + (v - 17.3) * 12.6

    y = 1.35
    c.path([(at(17.45) - 0.35, y), (at(17.55) + 0.35, y), (at(17.55) + 0.35, y + 1.05), (at(17.45) - 0.35, y + 1.05)], closed=True, color=None, fill=tint(MARK, 0.88))
    c.arrow((0.4, y), (13.1, y), width=1.0)
    for k in range(10):
        v = 17.3 + k / 10
        c.segment((at(v), y - 0.09), (at(v), y + 0.09), width=0.8)
        c.text((at(v), y - 0.15), f"{v:.1f}", pos="below", gap=1)
    for k, v in enumerate(RUNS):
        c.circle((at(v), y + 0.32), 0.12, n=24, width=0.8, fill=MARK)
        c.text((at(v), y + 0.48), str(k + 1), pos="above", gap=1)
    c.circle((at(TRIAL), y + 0.32), 0.12, n=24, width=1.0, fill="white")
    words(c, at(TRIAL) - 0.1, 2.75, ["the trial, 18.10 mL:", "too far, so it stays out"], pos="center")
    c.arrow((at(17.5), 3.35), (at(17.5), 2.5), color=MARK, width=1.3)
    words(c, at(17.5), 4.1, ["mean of the three runs:", "17.50 mL"], color=MARK)
    words(c, 6.73, 0.3, "volume from the burette, mL")
