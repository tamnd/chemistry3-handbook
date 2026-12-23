"""E1, Chapter 5, fig:tea-day-of-cups. Four cups on a day, and what is left at eleven at night."""

from _e1_05 import CAFFEINE, COFFEE, day, left, mug, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CUPS = [(h, 90) for h in (8, 12, 16, 20)]
AT = left(23, CUPS, 5)
assert round(AT) == 124


@figure("e1-05-day-of-cups", size=(FULL, 2.75), kind="graph",
        alt="Milligrams against the hour of the day with one cup of 90 mg at 8, 12, 16 and 20. The curve jumps at each cup and falls between them. At eleven at night 124 mg are left.")
def day_of_cups(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (6, 24.6), (0, 250), box=(1.1, 0.85, 12.1, 5.0))
    f.axes("", "", xticks=(8, 12, 16, 20, 23), yticks=(0, 50, 100, 150, 200, 250))
    say(c, 1.3, 5.45, "mg of caffeine in the body", pos="right")
    say(c, 12.4, 0.85, "hour", pos="right")
    for h, _ in CUPS:
        mug(c, f(h, 0)[0], 5.75, 0.6, 0.62, 0.8, COFFEE)
    c.path([f(*q) for q in day(CUPS, 5, 6, 24)], color=CAFFEINE, width=2.0)
    c.segment(f(23, 0), f(23, 240), color="muted", width=0.9, dash="dashed")
    c.circle(f(23, AT), 0.11, color=CAFFEINE, width=0.8, fill=CAFFEINE)
    say(c, f(23, 0)[0] + 0.15, f(0, AT)[1] + 0.35, f"{AT:.0f} mg", pos="right")
