"""O1, Chapter 7, fig:hil-ladder-of-half-lives. The height of a hill against the half-life at 25 °C, on an axis of powers of ten."""

import math

from _o1_07 import HILL, YEAR, half, page, tint, words

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

MARKS = ((1e-9, "1 ns"), (1e-6, "1 µs"), (1e-3, "1 ms"), (1.0, "1 s"), (60.0, "1 min"), (3600.0, "1 h"), (86400.0, "1 day"), (YEAR, "1 year"),
         (100 * YEAR, "100 years"), (1e6 * YEAR, "1 million years"))
ROWS = (40, 60, 70, 80, 90, 100, 110, 120, 130, 150)
assert words(half(60)) == "3.6 ms" and words(half(40)) == "1.1 µs" and words(half(130)) == "210 years"


@figure("o1-07-ladder-of-half-lives", size=(FULL, 3.5), kind="graph",
        alt="A graph of the half-life at 25 degrees Celsius against the height of the hill from 30 to 160 kilojoule per mole. The axis of time goes in "
            "powers of ten from a nanosecond to a hundred million years, and the points lie on a straight line: 1 microsecond at 40, 12 seconds at 80, "
            "11 minutes at 90, 10 hours at 100, 24 days at 110, 4 years at 120 and 200 years at 130.")
def ladder(c):
    page(c, FULL, 3.5)
    f = ph.Frame(c, (30, 160), (-9, 15.7), box=(2.6, 1.0, 12.6, 8.5))
    c.region([f(30, 0), f(160, 0), f(160, math.log10(100 * YEAR)), f(30, math.log10(100 * YEAR))], color=HILL, k=0.92)
    c.text(f(32, 8.4), "what a person can watch", pos="right", gap=0, color=HILL)
    for s, name in MARKS:
        y = math.log10(s)
        c.path([f(30, y), f(160, y)], color="light", width=0.5, layer=BACK)
        c.text(f(30, y), name, pos="left", gap=3, size="footnotesize")
    for h in range(40, 161, 20):
        c.label(f(h, -9), str(h), pos="below", gap=3, size="footnotesize", tick=True)
        c.segment(f(h, -9), f(h, -8.75), color="ink", width=0.5)
    c.segment(f(30, -9), f(161, -9), color="ink", width=0.5)
    c.segment(f(30, -9), f(30, 15.9), color="ink", width=0.5)
    c.text((7.6, 0.1), "height of the hill (kJ/mol)", pos="center")
    c.text((0.1, 8.75), "half-life", pos="right", gap=0)
    f.curve(lambda h: math.log10(half(h)), 32, 158, color=HILL, width=1.4)
    for h in ROWS:
        p = f(h, math.log10(half(h)))
        c.circle(p, 0.085, color=HILL, width=0.9, fill=tint(HILL, 0.3))
        c.text(p, words(half(h)).replace("670000 years", "670,000 years"), pos="below right", gap=3)
