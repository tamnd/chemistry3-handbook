"""T2, Chapter 5, fig:cnv-choose-what-stays. Four choices for the step from 1 L to 1000 L. The moving figure
interactive/cnv-choose-what-stays has the same rules."""

import math

from _t2 import GREY, HEAT, MOLECULES, SUGAR, WATER, says, words
from _t2_05 import BACK, grow, page, rect, ten, tint

from chb.figlib import FULL, figure

CHOICES = (("power", ["the same power", "for each litre"]), ("tip", ["the same speed", "of the tip"]), ("number", ["the same", "Reynolds number"]), ("time", ["the same", "mixing time"]))
BARS = (("power", HEAT, "power for each litre"), ("tip", MOLECULES, "speed of the tip"), ("number", WATER, "Reynolds number"), ("time", SUGAR, "mixing time"))


@figure("t2-05-choose-what-stays", size=(FULL, 3.6), kind="graph",
        alt="Four groups with four bars each on an axis in powers of ten. A bar up means more and a bar down means less. In each group "
            "one bar is missing, and a ring at 1 stands in its place: this is what was kept.")
def views(c):
    page(c, FULL, 3.6)
    zero, unit = 5.65, 0.86
    for k in range(-4, 3):
        c.segment((1.4, zero + unit * k), (13.2, zero + unit * k), color="ink" if k == 0 else tint(GREY, 0.65), width=1.0 if k == 0 else 0.5, layer=BACK)
        words(c, 1.25, zero + unit * k, ten(k), pos="left")
    words(c, 1.0, 7.95, "how many times", pos="right")
    for i, (keep, name) in enumerate(CHOICES):
        x = 1.75 + 2.95 * i
        now = grow(keep)
        for j, (what, ink, _) in enumerate(BARS):
            v = math.log10(now[what])
            a = x + 0.62 * j
            if abs(v) < 1e-9:
                assert what == keep
                c.circle((a + 0.25, zero), 0.15, color=ink, width=1.8, fill="white")
                continue
            rect(c, a, min(zero, zero + unit * v), a + 0.5, max(zero, zero + unit * v), colour=ink, fill=ink, k=0.35, width=0.6)
        words(c, x + 1.18, 1.5, name)
    for x, (_, ink, name) in zip((0.4, 4.2, 7.3, 10.75), BARS):
        rect(c, x, 0.42, x + 0.25, 0.67, colour=ink, fill=ink, k=0.35, width=0.6)
        words(c, x + 0.35, 0.53, name, pos="right", colour=ink)
    says(c, 13.2, 7.95, "computed")
