"""E1, Chapter 4, fig:sun-redness. How strongly each wavelength reddens skin, on a scale of tens, and what UVB and UVA make of it on the ground."""

import csv
import math

from _e1_04 import UVA, UVB, lines, page, quad, redness, say, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

with open("data/E1/sun-and-redness/extract/light.csv", encoding="utf-8") as g:
    ROWS = [(int(r["wavelength_nm"]), float(r["ground_W_m2_nm"])) for r in csv.DictReader(g) if int(r["wavelength_nm"]) <= 400]


def area(f, a, b):
    p = [(w, f(w, v)) for w, v in ROWS if a <= w <= b]
    return sum((u + v) / 2 * (y - x) for (x, u), (y, v) in zip(p, p[1:], strict=False))


POWER = area(lambda w, v: v, 280, 320) / area(lambda w, v: v, 280, 400)
RED = area(lambda w, v: v * redness(w), 280, 320) / area(lambda w, v: v * redness(w), 280, 400)
assert round(100 * POWER) == 3 and round(100 * RED) == 68
assert 11 < redness(300) / redness(312) < 14


@figure("e1-04-redness-curve", size=(FULL, 2.6), kind="graph",
        alt="How strongly light reddens skin, against the wavelength, on a scale of tens. It is 1 up to 298 nm, falls to one hundredth near 320 nm and to one thousandth near 340 nm. "
            "Two bars beside it: UVB is 3 percent of the ultraviolet power on the ground and makes 68 percent of the redness.")
def red(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (280, 400), (-4, 0.3), box=(1.6, 0.95, 7.6, 5.6))
    for a, b, colour in ((290, 320, UVB), (320, 400, UVA)):
        quad(c, f(a, 0)[0], f(0, -4)[1], f(b, 0)[0], f(0, 0.3)[1], fill=tint(colour, 0.87), layer=BACK)
    f.axes("", "", xticks=(280, 320, 360, 400), yticks=(-4, -3, -2, -1, 0), yticklabels=("0.0001", "0.001", "0.01", "0.1", "1"))
    say(c, 4.6, 0.25, "wavelength in nm")
    say(c, 0.4, 6.15, "how strongly it reddens skin", pos="right")
    c.path([f(w, math.log10(redness(w))) for w in range(280, 401)], color="ink", width=2.0)
    say(c, f(308, 0)[0], f(0, -3.6)[1], "UVB", UVB)
    say(c, f(360, 0)[0], f(0, -2.4)[1], "UVA", UVA)
    x0, k = 8.5, 4.3
    for y, share, words in ((4.45, POWER, "the ultraviolet power on the ground"), (2.55, RED, "the redness that it makes")):
        lines(c, x0, y + 0.62, (words,), pos="right") if len(words) < 30 else lines(c, x0, y + 1.0, ("the ultraviolet power", "on the ground"), pos="right")
        quad(c, x0, y - 0.28, x0 + k * share, y + 0.28, fill=tint(UVB, 0.45), colour=UVB)
        quad(c, x0 + k * share, y - 0.28, x0 + k, y + 0.28, fill=tint(UVA, 0.6), colour=UVA)
    say(c, x0 + 0.2, 3.9, r"UVB 3\%", UVB, "right")
    say(c, x0 + k, 3.9, r"UVA 97\%", UVA, "left")
    say(c, x0 + 0.5 * k * RED, 2.55, r"UVB 68\%")
    say(c, x0 + k * (RED + 1) / 2, 2.55, r"32\%")
