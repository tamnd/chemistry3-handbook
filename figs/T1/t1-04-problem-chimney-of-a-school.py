"""T1, Chapter 4, problems. fig:rxb-problem-chimney-of-a-school. The oxygen of the dry gas on five days (invented readings)."""

from _t1 import SUGAR, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.9
DAYS = {"Monday": 3.9, "Tuesday": 4.1, "Wednesday": 4.0, "Thursday": 6.1, "Friday": 7.9}
assert [round(89.5 * x / (21 - x), 1) for x in DAYS.values()] == [20.4, 21.7, 21.1, 36.6, 54.0]


@figure("t1-04-problem-chimney-of-a-school", size=(FULL, H), kind="graph",
        alt="Five points, one for each school day: 3.9 percent of oxygen in the dry gas on Monday, 4.1 on Tuesday, 4.0 on Wednesday, 6.1 on Thursday and 7.9 on Friday. The readings are invented.")
def way(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 5), (0, 10), box=(1.5, 1.1, 12.8, 6.4))
    f.axes("", r"\text{oxygen in the dry gas}", "", r"\%", xticks=[], yticks=range(0, 11, 2))
    c.path([f(k + 0.5, v) for k, v in enumerate(DAYS.values())], color=SUGAR, width=1.0, dash="dashed")
    for k, (day, v) in enumerate(DAYS.items()):
        c.point(f(k + 0.5, v), color=SUGAR, r=3.0)
        words(c, *f(k + 0.5, v + 0.9), f"{v:.1f}")
        words(c, *f(k + 0.5, -0.8), day)
