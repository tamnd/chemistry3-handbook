"""T1, Chapter 6, Section 4. One air at 10 and at 25 °C: below the dew point a part of the water is no longer in the air. The moving
figure is interactive/vap-same-water."""

from _t1 import page
from _t1_06 import WATER, drop, p_star, rect, thermometer, tint, words

from chb.figlib import FULL, figure

H = 3.0
WATER_IN = 0.60 * p_star(25)
assert (f"{p_star(10):.2f}", f"{WATER_IN:.2f}", f"{p_star(25):.2f}") == ("1.23", "1.90", "3.17")


@figure("t1-06-same-water-other-percent", size=(FULL, H), kind="graph",
        alt="Two pictures of the same air. At 25 degrees Celsius the frame reaches to 3.17 kilopascals, the water fills 1.90 of it, and the air has 60 percent. At 10 degrees the frame reaches only to 1.23 kilopascals. It is full, the air has 100 percent, and the water that finds no place in it lies below as drops.")
def way(c):
    page(c, FULL, H)
    s, y0 = 1.35, 1.75
    for x, t in ((2.0, 25), (8.5, 10)):
        full, there = p_star(t), min(WATER_IN, p_star(t))
        rect(c, x + 1.2, y0, x + 3.0, y0 + s * there, colour=None, fill=tint(WATER, 0.5))
        rect(c, x + 1.2, y0, x + 3.0, y0 + s * full, width=1.6, dash="dashed")
        words(c, x + 2.1, y0 + s * full + 0.28, f"{full:.2f} kPa")
        words(c, x + 2.1, y0 + s * there / 2, f"{there:.2f}")
        thermometer(c, x, y0 + 0.2, 3.2, t / 40)
        words(c, x, 1.35, f"{t} °C")
        words(c, x + 2.1, 0.75, f"{100 * there / full:.0f} \\%", size="large")
    for k in range(6):
        drop(c, 9.95 + 0.26 * k, 1.42, 0.09)
    words(c, 11.75, 1.5, "drops", pos="right", colour=WATER)
    c.path([(5.9, 3.6), (7.6, 3.6)], arrow="->", width=1.3)
    words(c, 6.75, 4.0, "cool it")
