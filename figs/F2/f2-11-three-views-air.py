"""F2, Chapter 11, fig:air-three-views. Why an apple turns brown: what you see, what the molecules do, the symbols.

The molecule is catechol, the simplest of the substances that the enzyme of an apple can use. Two of it and one oxygen give two of a yellow quinone and two of water.
"""

import math

from _f2_03 import spline
from _f2_11 import tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BROWN = "#9A6A2F"
FLESH = "#EFE3A8"


def _ring(r, k):
    return r * math.cos(math.radians(60 * k)), r * math.sin(math.radians(60 * k))


_C = [("C", *_ring(0.8, k)) for k in range(6)]
_O = [("O", *_ring(1.6, 0)), ("O", *_ring(1.6, 1))]
_H = [("H", *_ring(1.42, k)) for k in range(2, 6)]
SHAPES = {"C6H6O2": _C + _O + _H + [("H", 1.95, -0.42), ("H", 0.61, 1.9)], "C6H4O2": _C + _O + _H}
ch.conserved({"C6H6O2": 2, "O2": 1}, {"C6H4O2": 2, "H2O": 2})


def half(c, x, y, s, brown):
    out = [(0, 1.15), (0.55, 1.42), (1.3, 1.15), (1.55, 0.2), (1.2, -0.95), (0.45, -1.35), (0, -1.2), (-0.45, -1.35), (-1.2, -0.95), (-1.55, 0.2), (-1.3, 1.15), (-0.55, 1.42)]
    c.polygon(spline([(x + s * a, y + s * b) for a, b in out], 5, closed=True), fill=FLESH, color="#A8322A", width=2.2)
    c.path([(x, y + s * 1.12), (x + 0.12 * s, y + s * 1.75)], color="#6B4A2B", width=2.0)
    if brown:
        for a, b, w, h in ((-0.75, 0.45, 0.45, 0.4), (0.8, 0.5, 0.42, 0.45), (-0.7, -0.6, 0.4, 0.3), (0.7, -0.55, 0.42, 0.34)):
            c.path([(x + s * (a + w * math.cos(t) * (1 + 0.14 * math.sin(3 * t))), y + s * (b + h * math.sin(t))) for t in [i * math.pi / 9 for i in range(18)]], closed=True, smooth=True,
                   fill=tint(BROWN, 0.35), color=None)
    c.path([(x, y + 0.45 * s), (x + 0.2 * s, y), (x, y - 0.45 * s), (x - 0.2 * s, y)], closed=True, smooth=True, fill=tint(BROWN, 0.1), color=None)


@figure("f2-11-three-views-air", size=(FULL, 2.45), panels=3, kind="three-views",
        alt="Three panels. What you see: half an apple, pale, and below it the same half with brown patches. What the particles do: two ring molecules with two OH groups each and one molecule "
            "of oxygen; below an arrow two ring molecules without the four hydrogen atoms and two molecules of water. What the symbols say: 2 C6H6O2 + O2 gives 2 C6H4O2 + 2 H2O.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    half(see, 5, 7.15, 1.2, False)
    half(see, 5, 1.95, 1.2, True)
    see.arrow((5, 5.25), (5, 4.4), width=1.0)
    for y, kind, turn in ((7.4, "C6H6O2", 0), (2.3, "C6H4O2", 0)):
        for x in (2.1, 7.5):
            ch.molecule(do, (x, y), kind, r=0.46, turn=turn, shapes=SHAPES)
    ch.molecule(do, (5.0, 8.7), "O2", r=0.46, turn=20)
    do.arrow((5, 5.6), (5, 4.6), width=1.0)
    for x, turn in ((4.8, 0), (5.0, 180)):
        ch.molecule(do, (x, 3.75 if turn else 0.75), "H2O", r=0.46, turn=turn)
    symbols.label((5, 7.3), r"2\," + ch.tex("C6H6O2") + "+" + ch.tex("O2"), pos="center")
    symbols.label((5, 5.9), r"\downarrow", pos="center")
    symbols.label((5, 4.5), r"2\," + ch.tex("C6H4O2") + r"+2\," + ch.tex("H2O"), pos="center")
    symbols.text((5, 2.5), "yellow, then", pos="center")
    symbols.text((5, 1.7), "brown", pos="center")
