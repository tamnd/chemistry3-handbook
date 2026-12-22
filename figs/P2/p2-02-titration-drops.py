"""P2, Chapter 2, fig:sol-titration-drops. Five flasks around the last drop, and the free hydroxide in each, computed."""

import math

from _p2_02 import MARK, tint
from _p2_02_acid import PINK, hydroxide_free

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

COLOURS = "real"   # dark mode of the site keeps them

READ = (41.50, 41.55, 41.60, 41.65, 41.70)
LOW, HIGH = 1e-14 / 10 ** -8.5, 1e-14 / 10 ** -9.0          # phenolphthalein: colourless to pH 8.5, deep above 9 (PubChem)
FREE = [hydroxide_free(v) for v in READ]
RATIO = FREE[3] / FREE[1]
assert 110 < RATIO < 125
assert FREE[1] < LOW < FREE[2] < HIGH < FREE[3]


@figure("p2-02-titration-drops", size=(FULL, 3.1), kind="drawing",
        alt="Five flasks at the burette readings 41.50, 41.55, 41.60, 41.65 and 41.70 millilitres. The first two are clear, "
            "the third is faintly pink, the last two are pink. Below, on a log axis, the free hydroxide jumps by a factor "
            "of more than one hundred between the second and the fourth.")
def titration_drops(c):
    f = pl.Frame(c, (0, 5), (-7, -3.4), box=(0, 0, 13.0, 4.0))
    f.axes("", "[\\mathrm{OH^-}]", yunit="mol/L", xticks=[], yticks=[-7, -6, -5, -4], yticklabels=["10^{-7}", "10^{-6}", "10^{-5}", "10^{-4}"])
    a, b = f(0, math.log10(LOW)), f(5, math.log10(HIGH))
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, width=0, fill=tint(PINK, 0.8))
    c.text((0.2, (a[1] + b[1]) / 2), "indicator changes", pos="right", gap=0)
    for k, (v, free, pale) in enumerate(zip(READ, FREE, (None, None, 0.86, 0.5, 0.42), strict=True)):
        x, y = f(k + 0.5, math.log10(free))
        c.circle((x, y), 0.13, color=None, fill=MARK)
        flask = [(x - 0.95, 5.0), (x + 0.95, 5.0), (x + 0.28, 6.7), (x + 0.28, 7.5), (x - 0.28, 7.5), (x - 0.28, 6.7)]
        level = 0.62
        inner = [(x - 0.95, 5.0), (x + 0.95, 5.0), (x + 0.95 - 0.67 * level, 5.0 + 1.7 * level), (x - 0.95 + 0.67 * level, 5.0 + 1.7 * level)]
        c.path(inner, closed=True, color=None, width=0, fill=tint(PINK, pale) if pale else tint("#5B8DB8", 0.84))
        c.path([flask[4], flask[5], flask[0], flask[1], flask[2], flask[3]], width=1.0)
        c.text((x, 8.0), f"{v:.2f} mL")
