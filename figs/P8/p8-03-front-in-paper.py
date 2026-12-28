import math

from _p8_03 import EDGE, dot, page, table

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


@figure("p8-03-front-in-paper", size=(FULL, 2.55), kind="graph",
        alt="Two graphs of the height of the water front in a strip of paper. Left against the time from 0 to 10 minutes: the points rise "
            "fast at first and then more slowly, from 25 millimetres at half a minute to 92 at ten minutes. Right against the square root "
            "of the time: the points lie nearly on a line at first and stay below the straight line of the law later.")
def front(c):
    page(c, FULL, 2.55)
    rows = [(float(r["t_s"]) / 60, 10 * float(r["h_cm_strip_20mm"])) for r in table("water-in-paper", "extract", "heights.csv") if r["h_cm_strip_20mm"]]
    one = next(h for t, h in rows if t == 1)
    f = ph.Frame(c, (0, 10), (0, 120), box=(1.0, 1.15, 5.9, 5.5))
    f.axes(r"\text{min}", r"\text{height, mm}", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 20, 40, 60, 80, 100, 120])
    f.curve(lambda t: one * math.sqrt(t), 0, 10, color=EDGE, width=1.8)
    for t, h in rows:
        dot(c, f(t, h), r=0.08)
    g = ph.Frame(c, (0, 3.4), (0, 120), box=(7.6, 1.15, 12.4, 5.5))
    ks = [0, 1, 2, 4, 6, 10]
    g.axes(r"\text{min}", r"\text{height, mm}", xticks=[math.sqrt(k) for k in ks], yticks=[0, 20, 40, 60, 80, 100, 120],
           xticklabels=[str(k) for k in ks])
    g.curve(lambda s: one * s, 0, 3.4, color=EDGE, width=1.8)
    for t, h in rows:
        dot(c, g(math.sqrt(t), h), r=0.08)
    c.text((3.4, 0.25), r"\strut time")
    c.text((9.9, 0.25), r"\strut the same times, spaced as the square root")
    x, y = f(5.2, 100)
    c.text((x, y), r"\strut the law", color=EDGE)
