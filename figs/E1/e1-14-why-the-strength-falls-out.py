"""E1, Chapter 14, fig:day-strength. The drops of the standard and of the juice for three strengths of the iodine."""

from _e1 import page
from _e1_14 import say

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("e1-14-why-the-strength-falls-out", size=(WIDE, 2.75), kind="graph",
        alt="A graph of the drops for the juice against the drops for the standard. Three points lie on one line through zero: 14.5 and 16.5 drops for a strong "
            "iodine, 29 and 33 for the normal one, 58 and 66 for a weak one.")
def strength(c):
    page(c, WIDE, 2.75)
    f = ph.Frame(c, (0, 70), (0, 80), box=(1.5, 1.25, 8.9, 6.4))
    f.axes(r"\text{drops for the standard}", r"\text{drops for the juice}", xticks=[0, 20, 40, 60], yticks=[0, 20, 40, 60, 80])
    c.curve([f(0, 0), f(67, 67 * 33 / 29)], color="#1D4ED8", width=1.6)
    for s, words in ((0.5, "iodine twice as strong"), (1, "the iodine of the lab"), (2, "iodine half as strong")):
        p = f(29 * s, 33 * s)
        c.points([p], color="#1D4ED8", r=2.6)
        if s < 2:
            say(c, p[0] + 0.25, p[1] - 0.2, words, pos="right")
        else:
            say(c, p[0] - 0.25, p[1] + 0.1, words, pos="left")
