"""T1, Chapter 8, Section 6. Two ways from water of 20 to steam of 100 degrees Celsius, with one sum."""

from _t1 import ENERGY, page, words
from _t1_08 import MASS, WATER, dot
from _t1_ideas import box, link
from _t1_numbers import STEAM

from chb.figlib import FULL, figure

H = 2.7
A, B = STEAM[100][1] - STEAM[20][1], STEAM[100][2]
C = STEAM[20][2]
D = STEAM[100][1] + STEAM[100][2] - STEAM[20][1] - STEAM[20][2]
assert (f"{A:.1f}", f"{C:.1f}") == ("335.2", "2453.5") and abs(D - 138.1) < 0.11 and round(A + B) == round(C + D) == 2592


@figure("t1-08-route-does-not-matter", size=(FULL, H), kind="drawing",
        alt="Four boxes as the corners of a square. From water of 20 degrees Celsius one way goes up to water of 100 degrees with 335.2 kilojoules for one kilogram and then across to steam of 100 degrees with 2256.5. The other way goes across to thin steam of 20 degrees with 2453.5 and then up to steam of 100 degrees with 138.1. Both sums are 2592.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 2.5, 10.9, 1.2, 5.4
    a = box(c, x0, y0, 3.2, 1.1, ["water", "20 °C"], WATER)
    b = box(c, x0, y1, 3.2, 1.1, ["water", "100 °C"], WATER)
    d = box(c, x1, y0, 3.2, 1.1, ["thin steam", "20 °C, 2.3 kPa"], MASS)
    e = box(c, x1, y1, 3.2, 1.1, ["steam", "100 °C, 101.4 kPa"], MASS, strong=True)
    link(c, a, b, "", colour=ENERGY, width=1.6)
    link(c, b, e, "", colour=ENERGY, width=1.6)
    link(c, a, d, "", colour=WATER, width=1.6)
    link(c, d, e, "", colour=WATER, width=1.6)
    words(c, x0 + 0.2, 3.6, ["warm it", f"{A:.1f}"], pos="right", colour=ENERGY)
    words(c, 6.73, y1 + 0.5, f"boil it at 100 °C: {B:.1f}", colour=ENERGY)
    words(c, 6.73, y0 - 0.5, f"boil it at 20 °C: {C:.1f}", colour=WATER)
    words(c, x1 - 0.2, 3.0, ["warm it and press", "it together: 138.1"], pos="left", colour=WATER)
    words(c, 6.2, 4.1, "both sums: 2592 kJ", size="large")
    assert dot
