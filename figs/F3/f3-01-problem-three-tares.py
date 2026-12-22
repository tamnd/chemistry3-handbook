"""F3, Chapter 1, fig:val-problem-three-tares. The display of a kitchen scale while somebody bakes."""

from _f3_01 import MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

BOWL, FLOUR, MILK = 310, 250, 160                      # g, made up
LEFT = -(BOWL + FLOUR)
assert LEFT == -560
# time in min, display in g; the flour and the milk come in slowly
COURSE = [(0, 0), (1, 0), (1, BOWL), (2, BOWL), (2, 0), (2.8, 0), (4.6, FLOUR), (5.4, FLOUR), (5.4, 0), (6.1, 0), (7.4, MILK), (8.6, MILK),
          (8.6, LEFT), (10, LEFT)]


@figure("f3-01-problem-three-tares", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The display against the time from 0 to 10 minutes. It jumps to 310 grams after one minute and falls to 0 at the first tare. "
            "Then it climbs to 250 grams and falls to 0 at the second tare. Then it climbs to 160 grams. After 8.6 minutes it drops to "
            "minus 560 grams and stays there.")
def problem_three_tares(c):
    f = ph.Frame(c, (0, 10), (-620, 400))
    f.axes("", "", xticks=range(0, 11, 2), yticks=range(-600, 401, 200), over=(0, 0))
    c.text(f(10, -760), "Time (min)", pos="left", gap=0)
    c.text(f(0, 455), "Display (g)", pos="center", gap=0)
    c.path([f(t, r) for t, r in COURSE], color=READ, width=1.5)
    for t, top in ((2, BOWL), (5.4, FLOUR)):
        c.arrow(f(t + 0.12, 385), f(t + 0.02, top + 12), color=MEAN, width=1.0)
        c.text(f(t + 0.2, 385), "tare", pos="right", gap=0, color=MEAN)
    for t, r, words, side in ((1.5, BOWL, "310", 38), (5.0, FLOUR, "250", 38), (8.0, MILK, "160", 38), (9.3, LEFT, "−560", 42)):
        c.text(f(t, r + side), words, pos="center")
