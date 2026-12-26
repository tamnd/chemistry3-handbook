"""F7, Chapter 14, fig:flx-opening. Two kinds of places in phosphorus pentafluoride, and one drawn signal, split into two lines."""

import numpy as np
from _f7_14 import BLUE, ORANGE, five, page, words

from chb.figlib import FULL, figure


def hill(x, at, high, wide=0.055):
    return high * wide ** 2 / ((x - at) ** 2 + wide ** 2)


@figure("f7-14-opening-two-kinds-one-line", size=(FULL, 2.75), kind="spectrum",
        alt="On the left a molecule of phosphorus pentafluoride: two fluorine atoms on an upright axis, 1.58 angstroms from phosphorus, and three in a flat triangle, 1.53 angstroms away. On the right two drawn spectra. The expected one has two pairs of lines with the strengths 3 and 2. The seen one has only one pair of equal lines.")
def opening(c):
    page(c, FULL, 2.75)
    five(c, (24, 16, 1.25, (2.6, 3.6)), order=("F",) * 5, fills=(ORANGE, ORANGE, BLUE, BLUE, BLUE), r=0.32)
    c.text((3.15, 5.75), "two on the axis, 1.58 Å", size="small", pos="right", gap=0)
    words(c, (2.6, 0.6), ("three in the triangle, 1.53 Å",))
    x = np.linspace(7.6, 13.1, 500)
    for y, title, lines in ((4.05, "expected: two kinds", ((8.75, 1.2, BLUE), (9.35, 1.2, BLUE), (11.6, 0.8, ORANGE), (12.2, 0.8, ORANGE))),
                            (0.8, "seen: one kind", ((9.9, 1.75, None), (10.5, 1.75, None)))):
        c.path([(v, y + sum(hill(v, a, h) for a, h, _ in lines)) for v in x], color="ink", width=1.5)
        c.segment((7.6, y - 0.08), (13.1, y - 0.08), color="muted", width=0.7)
        c.text((7.6, y + 2.2), title, pos="right", gap=0)
        for a, h, color in lines:
            if color:
                c.circle((a, y + h + 0.3), 0.14, fill=color, color="ink", width=0.8)
    c.text((9.8, 5.55), "3", size="small")
    c.text((12.65, 5.15), "2", size="small")
    c.text((10.2, 0.32), "split into two by phosphorus", size="small")
