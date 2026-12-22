"""F3, Chapter 12, fig:awt-data-seasons. How far a sample lies from the mean of its place, for each month, over the 336 places with 8 or more samples."""

import math

from _f3_12 import LIGHT
from _f3_12_rivers import BY, MEANS, mean, spread

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

MANY = [s for s, r in BY.items() if len(r) >= 8]
MONTH = {m: [h - MEANS[s] for s in MANY for d, h, _ in BY[s] if int(d[5:7]) == m] for m in range(1, 13)}
assert len(MANY) == 336 and (f"{mean(MONTH[3]):.1f}", f"{mean(MONTH[8]):.1f}") == ("-4.8", "4.5")
assert max(spread(v) / math.sqrt(len(v)) for v in MONTH.values()) < 0.5


@figure("f3-12-data-seasons", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="Twelve dots, one for each month, with short bars. They go from minus 2 in January down to minus 4.8 in March, through zero in May, up to "
            "plus 4.5 in August, and back to minus 1 in December.")
def data_seasons(c):
    f = ph.Frame(c, (0.4, 12.6), (-7, 7))
    c.path([f(0.4, 0), f(12.6, 0)], color="muted", width=0.7)
    for y in (-5, 0, 5):
        c.path([f(0.4, y), f(12.6, y)], color="light", width=0.4)
        c.tick(f(0.4, y), (1, 0))
        c.text(f(0.4, y), f"{y:+d}".replace("-", "−") if y else "0", pos="left", gap=3, size="footnotesize")
    c.path([f(0.4, -7), f(0.4, 7)], width=0.8)
    c.path([f(0.4, -7), f(12.6, -7)], width=0.8)
    c.text(f(0.4, 8.4), "difference from the mean of the place in ‰", pos="right", gap=0)
    for m, name in enumerate("JFMAMJJASOND", 1):
        c.text(f(m, -7), name, pos="below", gap=3, size="footnotesize")
        v = MONTH[m]
        y, u = mean(v), spread(v) / math.sqrt(len(v))
        c.segment(f(m, y - u), f(m, y + u), color=LIGHT, width=1.6)
        c.point(f(m, y), color=LIGHT, r=2.6)
