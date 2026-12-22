"""P1, Chapter 1, fig:ato-halving-foil. A ruler of halvings from ten centimetres to one atom of aluminium."""

import math

from _p1_01 import MARK, edge

from chb.figlib import FULL, figure, tint

STEP = 0.425                                               # cm on the page for one cut
START = 0.1                                                # m


def at(length):
    """The place on the page of a length in metres."""
    return STEP * math.log2(START / length)


ATOM_ = edge("Al") * 1e-12
assert START / 2 ** 28 > ATOM_ > START / 2 ** 29
assert f"{START / 2 ** 28 * 1e9:.2f} {START / 2 ** 29 * 1e9:.2f} {START / 2 ** 8 * 1e3:.2f}" == "0.37 0.19 0.39"
THINGS = ((START / 2 ** 8, 1.0, "end of the", "opening picture"), (16.5e-6, 2.35, "thickness", "of the foil"),
          (0.424e-6, 1.0, "a grain", "of Perrin"), (88e-9, 2.35, "gold", "leaf"), (ATOM_, 1.0, "one", "atom"))


@figure("p1-01-halving-foil", size=(FULL, 2.6), kind="graph",
        alt="A ruler with 29 equal steps. Each step is a cut in half. Below it are the lengths from 10 centimetres to 0.1 "
            "nanometres. Marks: the end of the opening picture after 8 cuts, the thickness of the foil near 13, a grain "
            "of Perrin near 18, gold leaf near 20, one atom between 28 and 29.")
def halving_foil(c):
    c.path([(0, 0), (at(1e-10), 0), (at(1e-10), 0.55), (0, 0.55)], closed=True, fill=tint("#B45309", 0.85), width=0.8)
    for k in range(30):
        c.segment((k * STEP, 0.55), (k * STEP, 0.3 if k % 4 else 0.12), width=0.7 if k % 4 else 1.1)
    for k in (0, 4, 8, 12, 16, 20, 24, 28):
        c.text((k * STEP, 0.83), str(k), pos="center")
    for e, words in ((-1, "10 cm"), (-2, "1 cm"), (-3, "1 mm"), (-4, "0.1 mm"), (-5, "10 µm"), (-6, "1 µm"),
                     (-7, "0.1 µm"), (-8, "10 nm"), (-9, "1 nm"), (-10, "0.1 nm")):
        x = at(10.0 ** e)
        c.segment((x, 0), (x, -0.18), width=0.8)
        c.text((x, -0.45), words, pos="center")
    c.text((at(1e-10) / 2, -1.05), "length of the piece")
    c.text((-0.05, 1.35), "number of cuts", pos="right")
    for length, h, one, two in THINGS:
        x = at(length)
        c.arrow((x, h + 1.15), (x, 1.1 if abs(x / STEP - round(x / STEP / 4) * 4) < 0.9 else 0.62), color=MARK, width=1.0)
        c.text((x, h + 1.8), one, color=MARK)
        c.text((x, h + 1.4), two, color=MARK)
