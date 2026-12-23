"""E1, Chapter 5, fig:tea-half. One cup of 90 mg with a half-life of 5 h."""

from _e1_05 import CAFFEINE, day, page, say, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STEPS = [90 * 0.5 ** k for k in range(5)]
assert [round(s, 1) for s in STEPS] == [90, 45, 22.5, 11.2, 5.6]


@figure("e1-05-half-and-half-again", size=(FULL, 2.35), kind="graph",
        alt="Milligrams of caffeine against the hours after one cup. The curve falls from 90 to 45 after 5 hours, 22.5 after 10, 11 after 15 and 6 after 20 hours.")
def halves(c):
    page(c, FULL, 2.35)
    f = ph.Frame(c, (0, 21), (0, 100), box=(1.0, 0.85, 11.6, 4.95))
    f.axes("", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 25, 50, 75, 100))
    say(c, 1.2, 5.45, "mg of caffeine in the body", pos="right")
    say(c, 11.95, 0.85, "hours", pos="right")
    for k, s in enumerate(STEPS):
        a, b = f(5 * k - 0.3 if k else 0, 0), f(5 * k + 0.3, s)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=CAFFEINE, width=0.6, fill=tint(CAFFEINE, 0.7))
        say(c, f(5 * k, 0)[0] + 0.3, b[1] + 0.25, ("90", "45", "22.5", "11", "6")[k], pos="right")
    c.path([f(*q) for q in day([(0, 90)], 5, 0, 21, 0.1)], color=CAFFEINE, width=1.8)
