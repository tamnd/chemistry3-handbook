"""P3, Chapter 1, fig:zer-constant-volume. One closed bulb of nitrogen in the triple point cell and in boiling water, with the pressures of the table."""

from _p3 import STRUT, page
from _p3_01 import ratios
from _p3_01b import bulb, gas

from chb.figlib import FULL, figure

W, H = FULL, 3.0
assert abs(ratios()["nitrogen"][0][1] - 0.3102538 / 0.2270958) < 1e-6


@figure("p3-01-constant-volume-thermometer", size=(W, H), kind="apparatus",
        alt="The same closed bulb of nitrogen in two baths. Left: in a closed cell with water, ice and steam at 273.16 kelvin the gauge shows 0.2271 bar. Right: in boiling water at 373.12 kelvin "
            "it shows 0.3103 bar. The bulb has the same number of molecules both times.")
def thermometer(c):
    page(c, W, H)
    for x, reading, part, bath, words, hot in ((2.9, r"$p_3$ = 0.2271 bar", 0.2271, "ice", "water, ice and steam: 273.16 K", False),
                                              (9.4, r"$p$ = 0.3103 bar", 0.3103, "boil", "boiling water: 373.12 K", True)):
        q = bulb(c, x, 1.0, 0.72, reading, bath, words, full=0.5, part=part, hot=hot)
        gas(c, *q, 0.72, n=9, seed=4)
    c.text((6.15, 2.05), STRUT + "one bulb,")
    c.text((6.15, 1.6), STRUT + "two baths")
