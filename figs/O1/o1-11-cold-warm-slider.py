"""O1, Chapter 11, fig:cjg-slider. The share of the near product against time at three temperatures: the still picture of the moving figure."""

import math

import numpy as np
from _o1_11 import FAR, FIRST, NEAR, near_share, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.9
MINUTE, HOUR, DAY = 60, 3600, 86400
assert round(near_share(0, 0)) == 71 and round(near_share(40, 1e9)) == 15 and round(near_share(0, HOUR)) > 69 and near_share(40, DAY) < 15.1


@figure("o1-11-cold-warm-slider", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of the near product in percent against the time, from a second to a year, on a scale of powers of ten. All curves start near 70 and "
            "end near 15. At 40 degrees the fall is over after hours, at 20 degrees after a day, at 0 degrees after weeks.")
def slider(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 8), (0, 100), box=(1.5, 1.35, 12.9, 7.0))
    c.path([(1.5, 7.1), (1.5, 1.35), (12.95, 1.35)], color="ink", width=0.9)
    for v in range(0, 101, 25):
        c.segment(f(0, v), f(0, v) - np.array([0.1, 0]), color="ink", width=0.9)
        words(c, 1.28, f(0, v)[1], str(v), pos="left")
        if v:
            c.segment(f(0, v), f(8, v), color="muted", width=0.35)
    for s, text in ((1, "1 s"), (MINUTE, "1 min"), (HOUR, "1 h"), (DAY, "1 day"), (30 * DAY, "30 days"), (365 * DAY, "1 year")):
        x = math.log10(s)
        c.segment(f(x, 0), f(x, 0) - np.array([0, 0.1]), color="ink", width=0.9)
        if text:
            words(c, f(x, 0)[0], 1.0, text)
    words(c, 7.2, 0.4, "time after the start", "mutedtext")
    words(c, 1.75, 6.75, "share of the near product in percent", "mutedtext", "right")
    for celsius, colour, share, side in ((40, FAR, 45, "left"), (20, FIRST, 45, "left"), (0, NEAR, 45, "right")):
        xs = np.linspace(0, 8, 240)
        ys = [near_share(celsius, 10 ** x) for x in xs]
        c.path([tuple(f(x, y)) for x, y in zip(xs, ys, strict=True)], color=colour, width=1.8)
        k = next(i for i, y in enumerate(ys) if y < share)
        words(c, f(xs[k], 0)[0] + (0.15 if side == "right" else -0.15), f(0, share)[1], f"{celsius} °C", colour, side)
