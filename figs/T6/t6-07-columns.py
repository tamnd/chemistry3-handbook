"""T6, Chapter 7, section 3. The table of the pulse with its columns, and what each sum is good for."""

from _t6 import TANK, page, rect, says, tint, words
from _t6_07 import FULL, SALT, TIME, figure

H = 3.3
S1, S2 = sum(t * c for t, c in zip(TIME, SALT, strict=True)), sum(t * t * c for t, c in zip(TIME, SALT, strict=True))
assert (sum(SALT), S1, S2) == (40, 134, 584)


@figure("t6-07-columns", size=(FULL, H), kind="drawing",
        alt="A table with the columns t, c, t times c, and t squared times c, for the minutes 0 to 9. The sums are 40, 134 and 584. Beside the table stand three results: 40 is the area, 134 over 40 is the mean of 3.35 minutes, 584 over 40 minus the mean squared is 3.38, and its root is the spread of 1.84 minutes.")
def way(c):
    page(c, FULL, H)
    xs = (1.0, 2.7, 4.4, 6.2)
    for x, h in zip(xs, ("$t$", "$c$", "$t\\,c$", "$t^2c$"), strict=True):
        words(c, x, 7.65, h)
    c.segment((0.3, 7.35), (7.0, 7.35), width=1.2)
    for t, v in zip(TIME, SALT, strict=True):
        y = 6.95 - 0.52 * t
        for x, n in zip(xs, (t, v, t * v, t * t * v), strict=True):
            words(c, x, y, str(n), colour="mutedtext" if x == xs[0] else "ink")
    c.segment((0.3, 1.95), (7.0, 1.95), width=1.2)
    words(c, xs[0], 1.6, "sum")
    for x, n in zip(xs[1:], (40, S1, S2), strict=True):
        rect(c, x - 0.45, 1.33, x + 0.45, 1.87, colour=TANK, width=1.0, fill=tint(TANK, 0.85))
        words(c, x, 1.6, str(n))
    for y, a, b in ((6.4, "the area", "40 g min/L"), (4.6, "the mean", "134/40 = 3.35 min"), (2.8, "the spread", "584/40 − 3.35² = 3.38 min²")):
        words(c, 8.0, y + 0.4, a, pos="right", colour=TANK)
        words(c, 8.0, y - 0.1, b, pos="right")
    words(c, 8.0, 2.2, "root of it: 1.84 min", pos="right")
    says(c, 13.3, 0.35, "invented, with minutes and g/L")
