"""T1, Chapter 8, Section 1. A fall of 100 m, a speed of 40 m/s and one kelvin, for one kilogram of water, on one axis."""

from _t1 import ENERGY, MASS, page, tint, words
from _t1_08 import plot, rect

from chb.figlib import FULL, figure

H = 1.95
FALL, SPEED, KELVIN = 9.81 * 100 / 1000, 0.5 * 40**2 / 1000, 4.18
assert (f"{FALL:.2f}", f"{SPEED:.2f}") == ("0.98", "0.80") and round(2256.5 / KELVIN, -1) == 540


@figure("t1-08-small-terms", size=(FULL, H), kind="graph",
        alt="Three bars on one axis in kilojoules for one kilogram: a fall of 100 metres 0.98, a speed of 40 metres in a second 0.80, water one kelvin warmer 4.18. A note says that one kilogram of water that turns into steam would need a bar of 2256.5, which is 540 times as long as the bar for one kelvin.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (4.2, 1.2, 12.6, 3.9), (0, 5), (0, 3), range(6), (), "kJ for one kilogram")
    for k, (name, v, colour) in enumerate((("a fall of 100 m", FALL, MASS), ("a speed of 40 m/s", SPEED, MASS), ("one kelvin warmer", KELVIN, ENERGY))):
        y = 3.45 - 0.9 * k
        x = at(v, 0)[0]
        rect(c, 4.2, y - 0.27, x, y + 0.27, colour=colour, fill=tint(colour, 0.55))
        words(c, 4.05, y, name, pos="left")
        words(c, x + 0.08, y, f"{v:.2f}", pos="right")
    words(c, 7.9, 4.6, "water that turns into steam: 2256.5, a bar 540 times as long as the lowest one", colour="mutedtext")
