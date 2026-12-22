"""F1, Chapter 1, fig:uni-time-against-way. The time x²/D for water at 25 °C, on two scales of powers of ten."""

import math

from _f1_01 import D25, NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-01-time-against-way", size=(FULL, 3.3), kind="graph",
        alt="A straight line that rises from one nanometre, with a time below one nanosecond, to one metre, with a time of 14 years. Both axes "
            "go in powers of ten. When the way grows by a factor of ten, the time grows by a factor of a hundred. Points mark one "
            "micrometre, a tenth of a millimetre, one centimetre and one metre.")
def time_against_way(c):
    c.fixed = 1.0
    f = ph.Frame(c, (-9, 0), (-10, 9), box=(0, 0, 10.2, 6.0))
    f.axes("", "", xticks=range(-9, 1), xticklabels=[""] * 10, yticks=range(-9, 10, 3), yticklabels=[""] * 7)
    for x, name in ((-9, "1 nm"), (-6, "1 µm"), (-3, "1 mm"), (0, "1 m")):
        c.text(f(x, -10), name, pos="below", gap=5)
    for y, name in zip(range(-9, 10, 3), ("1 ns", "1 µs", "1 ms", "1 s", "10³ s", "10⁶ s", "10⁹ s"), strict=True):
        c.text(f(-9, y), name, pos="left", gap=5)
    c.text((10.55, 0), "way", pos="right", gap=0)
    c.text((0.2, 6.35), "time", pos="right", gap=0)
    f.curve(lambda x: 2 * x - math.log10(D25), -9, 0, color=NUMBER)
    for x, words in ((-6, "0.44 ms"), (-4, "4.4 s"), (-2, "12 h"), (0, "14 years")):
        y = 2 * x - math.log10(D25)
        c.circle(f(x, y), 0.09, fill=WHOLE, color="none")
        c.text(f(x, y), words, pos="above left", gap=3, color=WHOLE)
    a, b, d = f(-4, 2 * -4 + 8.64), f(-3, 2 * -4 + 8.64), f(-3, 2 * -3 + 8.64)
    c.path([a, b, d], color=UNIT, width=1.3)
    c.text((b[0], (b[1] + d[1]) / 2), r"$\times$ 100", pos="right", gap=4, color=UNIT)
    c.text(((a[0] + b[0]) / 2, a[1]), r"$\times$ 10", pos="below", gap=4, color=UNIT)
