"""B1, Chapter 6, fig:hbn-blood-measured. The curve of thirty people from the means of half pressure and Hill number (Woyke 2022)."""

from _b1 import page
from _b1_06 import BLOOD, LAZY, curve, frame, load, words
from _b1_numbers import MMHG
from chb.figlib import FILL, FULL, figure

H = 2.75
MEAN, SD, SLOPE = 27.1, 2.6, 2.55            # mmHg, mmHg, no unit: means of both groups of fifteen, spread over all thirty
LOW, MID, HIGH = ((MEAN + k * SD) / MMHG for k in (-1, 0, 1))
assert [round(v, 2) for v in (LOW, MID, HIGH)] == [3.27, 3.61, 3.96]


@figure("b1-06-blood-curve-measured", size=(FULL, H), kind="graph",
        alt="A graph of the share of taken seats against the pressure of oxygen in kilopascals. A thick red S curve with a pale band round it crosses one half at 3.6 kilopascals. A thin grey curve of one seat crosses it there. Before that point the S curve is lower, and after it the S curve is higher.")
def f(c):
    page(c, FULL, H)
    f = frame(c, 1.3, 1.0, 10.8, 5.1)
    ps = [14 * k / 140 for k in range(1, 141)]
    band = [f(p, load(p, LOW, SLOPE)) for p in ps] + [f(p, load(p, HIGH, SLOPE)) for p in reversed(ps)]
    c.polygon([f(0, 0), *band], fill="#F6D5DC", color=None, layer=FILL)
    curve(c, f, MID, 1, LAZY, width=1.0)
    curve(c, f, MID, SLOPE, BLOOD, width=1.9)
    c.helper(f(0, 0.5), f(MID, 0.5))
    c.helper(f(MID, 0.5), f(MID, 0))
    words(c, f(MID, 0.06), "3.6 kPa", "right", "ink")
    words(c, f(7.0, 0.80), "blood", "right", BLOOD)
    words(c, f(9.3, 0.665), "one seat", "center", LAZY)
