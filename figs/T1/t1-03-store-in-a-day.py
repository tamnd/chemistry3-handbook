"""T1, Chapter 3, Section 2. A water tower over a day: the flows above, the content below. Our round numbers."""

from _t1 import GREY, MASS, WATER, page, tint, words
from _t1_03 import plot

from chb.figlib import FULL, figure

H = 3.5
IN = 50
OUT = ((0, 6, 20), (6, 9, 100), (9, 17, 45), (17, 21, 90), (21, 24, 20))
content = [(0, 200)]
for a, b, q in OUT:
    content.append((b, content[-1][1] + (b - a) * (IN - q)))
assert content == [(0, 200), (6, 380), (9, 230), (17, 270), (21, 110), (24, 200)]
assert sum((b - a) * q for a, b, q in OUT) == 24 * IN == 1200


@figure("t1-03-store-in-a-day", size=(FULL, H), kind="graph",
        alt="Two graphs over the 24 hours of a day. Above: water in is a flat line at 50 cubic metres in an hour. Water out has steps: 20 until 6 o'clock, 100 until 9, 45 until 17, 90 until 21, then 20. Below: the content of the tower rises from 200 to 380 at 6 o'clock, falls to 230 at 9, rises to 270 at 17, falls to 110 at 21 and is back at 200 at midnight. Grey bands mark the hours in which out is larger than in.")
def way(c):
    page(c, FULL, H)
    hours = (0, 3, 6, 9, 12, 15, 18, 21, 24)
    up = plot(c, (1.6, 5.6, 12.6, 7.75), (0, 24), (0, 110), hours, (0, 50, 100), "", "m³ in an hour")
    low = plot(c, (1.6, 1.25, 12.6, 3.9), (0, 24), (0, 400), hours, (0, 100, 200, 300, 400), "hour of the day", "m³ in the tower")
    for a, b, q in OUT:
        if q > IN:
            for f, v in ((up, 110), (low, 400)):
                (x0, y0), (x1, y1) = f(a, 0), f(b, v)
                c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(GREY, 0.8), layer=0)
    c.path([up(0, IN), up(24, IN)], color=WATER, width=2.2)
    steps = [p for a, b, q in OUT for p in (up(a, q), up(b, q))]
    c.path(steps, color=MASS, width=1.8, dash="dashed")
    words(c, *up(3, 68), "in", colour=WATER)
    words(c, *up(3, 33), "out", colour=MASS)
    c.path([low(*p) for p in content], color="ink", width=2.2)
    for t, v in content:
        c.circle(low(t, v), 0.07, fill="white", width=1.0)
    words(c, *low(7.4, 372), "380", pos="right")
    words(c, *low(19.4, 82), "110", pos="center")
