"""P7, Chapter 5, fig:nst-tenth-of-the-ions. A silver strip in three moments."""

import math

from _p7 import STRUT, electron, ion, liquid, page, plate
from _p7_05 import TEN

from chb.figlib import FULL, figure

assert round(TEN) == 59
MANY = ((2.35, 4.6), (3.3, 4.9), (2.75, 3.85), (3.75, 4.15), (3.1, 3.2), (2.3, 2.75), (3.85, 3.3), (3.45, 2.45), (2.55, 1.95), (3.75, 1.75))
assert len(MANY) == 10
CASES = (("at rest", 10, 4, 4, 0, "as many land as leave"), ("nine of ten are gone", 1, 1, 4, 0, "more go than land"), ("at rest again", 1, 2, 2, 5, "59 mV lower"))


@figure("p7-05-tenth-of-the-ions", size=(FULL, 2.85), kind="particles",
        alt="Three pictures of a silver strip in water. Left: ten silver ions, four arrows to the metal and four away. Middle: one ion, one arrow to the metal and four away. "
            "Right: one ion, two arrows each way, and five electrons more in the metal, whose potential is 59 millivolts lower.")
def tenth(c):
    page(c, FULL, 2.85)
    for k, (title, ions, land, leave, extra, words) in enumerate(CASES):
        x = 0.25 + 4.42 * k
        c.text((x + 2.05, 6.85), STRUT + title)
        liquid(c, x + 0.25, 1.3, x + 4.1, 5.35)
        plate(c, x + 0.25, 1.3, x + 1.05, 6.2, "#A7AFB8")
        c.segment((x + 0.25, 1.3), (x + 4.1, 1.3), width=0.8)
        for px, py in MANY[:ions] if ions > 1 else MANY[3:4]:
            ion(c, x + px, py, 1, r=0.15)
        n = land + leave
        for j in range(n):
            y = 4.95 - (3.2 if n > 4 else 2.0) * j / (n - 1) - (0.5 if n == 4 else 0)
            to = j < land if n != 8 else j % 2 == 0
            if n == 4:
                to = j % 2 == 0
            c.arrow((x + 1.95, y), (x + 1.15, y), width=1.2, color="#BE123C") if to else c.arrow((x + 1.15, y), (x + 1.95, y), width=1.2, dash="dashed")
        for j in range(extra):
            electron(c, x + 0.65 + 0.17 * math.cos(2.5 * j), 5.75 - 0.75 * j, r=0.11)
        c.text((x + 2.05, 0.9), STRUT + words, color="accent" if k == 2 else "ink")
    c.arrow((2.2, 0.35), (1.4, 0.35), width=1.2, color="#BE123C")
    c.text((2.3, 0.35), STRUT + "an ion lands", pos="right", gap=1)
    c.arrow((5.6, 0.35), (6.4, 0.35), width=1.2, dash="dashed")
    c.text((6.5, 0.35), STRUT + "an ion leaves", pos="right", gap=1)
    electron(c, 10.1, 0.35)
    c.text((10.25, 0.35), STRUT + "one electron more", pos="right", gap=1)
