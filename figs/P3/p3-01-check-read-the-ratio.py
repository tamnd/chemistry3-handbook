"""P3, Chapter 1, fig:zer-check-read-the-ratio. One bulb in the triple point cell and in an unknown bath."""

from _p3 import page
from _p3_01b import bulb, gas

from chb.figlib import WIDE, figure

W, H = WIDE + 0.25, 2.65


@figure("p3-01-check-read-the-ratio", size=(W, H), kind="apparatus",
        alt="The same bulb of thin gas in two baths. In the triple point cell at 273.16 kelvin the gauge shows 0.600 bar. In a second bath with a question mark it shows 0.712 bar.")
def ratio(c):
    page(c, W, H)
    for x, reading, part, bath, words, hot in ((2.1, "0.600 bar", 0.6, "ice", "triple point: 273.16 K", False), (7.7, "0.712 bar", 0.712, "plain", "the bath: ? K", True)):
        q = bulb(c, x, 0.9, 0.62, reading, bath, words, full=1.0, part=part, hot=hot, w=3.2, h=2.6)
        gas(c, *q, 0.62, n=8, seed=6)
