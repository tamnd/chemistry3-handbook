"""S14, Chapter 1, fig:tie-check-curve. For the check question: the curve of a molecule X2 (it is O2)."""

import math

from _s14_01 import EV, MARK, PRICE, WAVE, page, well
from _s14 import morse

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# O2: length 120.752 pm and 1580.19 waves in a centimetre, NIST Chemistry WebBook.
LENGTH, WAVES = 120.752, 1580.19
DEPTH = PRICE["O=O"] - 3.7 / EV + WAVES * WAVE / 2
STIFF = 15.9949 / 2 * 1.66053907e-27 * (2 * math.pi * 2.99792458e10 * WAVES) ** 2
curve = morse(LENGTH, DEPTH, math.sqrt(STIFF / (2 * DEPTH * 1.602176634e-19)) * 1e-12)
assert f"{DEPTH:.1f}" == "5.2"


@figure("s14-01-check-read-a-curve", size=(WIDE, 2.4), kind="graph",
        alt="The curve of energy for two atoms X, with a fine grid. The lowest point is close to 120 pm and a little deeper than 5 eV below zero.")
def check_curve(c):
    page(c, WIDE, 2.4)
    f = ph.Frame(c, (0, 300), (-6, 1), box=(1.0, 0.75, 9.4, 5.4))
    f.axes("d", "E", "pm", "eV", xticks=range(0, 301, 20), xticklabels=[str(t) if t % 100 == 0 else "" for t in range(0, 301, 20)], yticks=range(-6, 2))
    well(f, curve, 85, 300, colour=MARK)
