"""S15, Chapter 10, fig:lit-liquid-to-gas. 18 mL of water and its steam."""

from _s15 import WATER, page
from _s15_10 import cube, words

from chb.figlib import FULL, figure

assert round(18.02 ** (1 / 3), 2) == 2.62 and round(30145 ** (1 / 3), 1) == 31.1        # cm; the volume is from webbook2026


@figure("s15-10-liquid-to-gas", size=(0.9 * FULL, 2.55), kind="drawing",
        alt="One mole of water twice, to one scale. Left a small cube with an edge of 2.6 cm: 18 mL of liquid. Right a large cube with an edge of 31 cm: 30.1 L of steam at 100 degrees and 1.013 bar.")
def draw(c):
    page(c, 0.9 * FULL, 2.55)
    k = 3.95 / 31.1
    cube(c, 2.1, 1.2, 2.62 * k, WATER)
    words(c, 2.4, 0.75, ["liquid", "18 mL"])
    c.arrow((3.6, 2.6), (5.0, 2.6), width=1.2)
    cube(c, 5.6, 1.2, 3.95)
    words(c, 7.57, 3.4, ["steam at 100 °C", "and 1.013 bar"])
    words(c, 7.57, 0.75, ["30.1 L"])
