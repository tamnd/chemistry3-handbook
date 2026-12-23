"""E1, Chapter 5, fig:tea-three-cups. Three cups of 90 mg at 8, 12 and 16 with a half-life of 5 h, and their sum until 8 the next morning."""

from _e1_05 import CAFFEINE, GREY, day, left, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CUPS = [(8, 90), (12, 90), (16, 90)]
assert round(left(23, CUPS, 5)) == 65 and round(left(32, CUPS, 5)) == 19


@figure("e1-05-three-cups-add", size=(FULL, 2.6), kind="graph",
        alt="Milligrams against the hour of the day, from 6 in the morning to 8 the next morning. Thin curves for three cups, and a thick one for the sum with its highest point of 172 mg at "
            "four in the afternoon. The sum is 65 mg at eleven at night and 19 mg at eight the next morning.")
def three(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (6, 32.6), (0, 200), box=(1.1, 0.85, 12.1, 5.6))
    f.axes("", "", xticks=(8, 12, 16, 20, 24, 28, 32), yticks=(0, 50, 100, 150, 200), xticklabels=("8", "12", "16", "20", "24", "4", "8"))
    say(c, 1.3, 6.1, "mg of caffeine in the body", pos="right")
    say(c, 12.4, 0.85, "hour", pos="right")
    for cup, dash in zip(CUPS, ("dotted", "dashed", "solid"), strict=True):
        c.path([f(*q) for q in day([cup], 5, cup[0], 32)], color=GREY, width=1.0, dash=dash)
    c.path([f(*q) for q in day(CUPS, 5, 6, 32)], color=CAFFEINE, width=2.2)
    for t, dx, dy in ((23, 0.2, 0.25), (32, -0.15, 0.4)):
        v = left(t, CUPS, 5)
        c.circle(f(t, v), 0.1, color=CAFFEINE, width=0.8, fill=CAFFEINE)
        say(c, f(t, 0)[0] + dx, f(0, v)[1] + dy, f"{v:.0f} mg", pos="right" if dx > 0 else "center")
    say(c, f(17.2, 0)[0], f(0, 172)[1], "the sum", CAFFEINE, "right")
