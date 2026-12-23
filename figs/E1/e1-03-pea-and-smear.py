"""E1, Chapter 3, fig:tee-pea. A smear and a pea of paste on two brushes, in true size."""

import math

from _e1 import page, tint
from _e1_03 import STRUT

from chb.figlib import FILL, FULL, figure

PEA = 0.7                                                   # cm across
assert round(1.3 * math.pi / 6 * PEA ** 3, 2) == 0.23 and round(1.3 * math.pi / 6 * 0.6 * 0.3 ** 2, 2) == 0.04


@figure("e1-03-pea-and-smear", size=(FULL, 1.6), kind="drawing",
        alt="Two heads of brushes from the side. On the left lies a thin smear of paste, 6 millimetres long and 3 millimetres high. On the right lies a ball, 7 millimetres "
            "across. A bar shows one centimetre.")
def pea(c):
    page(c, FULL, 1.6)
    for x, words, mass in ((1.0, "a smear, like a grain of rice", "about 0.04 g"), (6.4, "a pea", "about 0.25 g")):
        c.rounded_rect(x, 1.0, x + 4.3, 1.25, 0.1, color="#0F6868", width=0.8, fill=tint("#0F6868", 0.6), layer=FILL)
        for k in range(8):
            a = x + 0.12 + 0.235 * k
            c.path([(a, 1.25), (a + 0.19, 1.25), (a + 0.19, 2.2), (a, 2.2)], closed=True, color="#94A3B8", width=0.6, fill="white", layer=FILL)
        c.text((x + 1.05, 3.45), STRUT + words, pos="center" if x > 5 else "center")
        c.text((x + 1.05, 0.5), STRUT + mass)
    c.path([(2.05 + 0.3 * math.cos(t / 20 * math.pi), 2.2 + 0.15 + 0.15 * math.sin(t / 20 * math.pi)) for t in range(41)], closed=True, color="#0284C7", width=0.8,
           fill=tint("#0284C7", 0.6))
    c.circle((7.45, 2.2 + PEA / 2), PEA / 2, color="#0284C7", width=0.8, fill=tint("#0284C7", 0.6))
    c.segment((11.6, 1.4), (12.6, 1.4), color="ink", width=2.0)
    c.text((12.1, 1.0), STRUT + "1 cm")
