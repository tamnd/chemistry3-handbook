"""P2, Chapter 2, fig:sol-size-ruler. Why milk is white and salt water is clear: the sizes on a log ruler, beside the waves
of light."""

import math

from _p2_02 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as pl

# Sizes in nm. The ion with its water: twice the sum of the way to the far hydrogen, 0.297 nm (mancinelli2007), and 0.05 nm
# for the hydrogen atom. The sugar molecule: the cube root of the space of one molecule in the crystal, 342.3 g/mol and
# 1.59 g/cm3. The drop of fat: the thousandth of a millimetre of the text. A grain of table salt: about 0.3 mm.
ION = 2 * (0.297 + 0.05)
SUGAR_NM = (342.3 / 1.59 / 6.02214076e23) ** (1 / 3) * 1e7
assert round(ION, 1) == 0.7 and round(SUGAR_NM, 1) == 0.7
LIGHT = (400, 700)


@figure("p2-02-size-ruler", size=(FULL, 1.75), kind="graph",
        alt="A log ruler from 0.1 nanometres to 1 millimetre. An ion with its water and a sugar molecule are near 0.7 "
            "nanometres, a drop of fat in milk is at 1000 nanometres and a grain of salt at 300,000. A band at 400 to 700 "
            "nanometres marks the waves of visible light. It lies close to the drop of fat and far from the ion.")
def size_ruler(c):
    f = pl.Frame(c, (-1, 6), (0, 4), box=(0, 0, 23.5, 3.7))
    p, q = f(math.log10(LIGHT[0]), 0), f(math.log10(LIGHT[1]), 4)
    c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=None, width=0, fill=tint(MARK, 0.7))
    f.axes("", "", xticks=range(-1, 7), yticks=[],
           xticklabels=[f"\\text{{{w}}}" for w in ("0.1 nm", "1 nm", "10 nm", "100 nm", "0.001 mm", "0.01 mm", "0.1 mm", "1 mm")])
    c.text(((p[0] + q[0]) / 2, q[1] + 0.4), "waves of light", color=MARK)
    for x, r, colour, words, dx in ((math.log10(ION), 0.16, el.colour("Na"), "ion with its water, sugar molecule", 2.3),
                                    (3, 0.3, "#E8D9A8", "fat in milk", 0.9), (math.log10(3e5), 0.5, "white", "grain of salt", 0)):
        c.circle(f(x, 1.6), r, width=0.6, fill=colour)
        c.text(f(x, 1.6) + (dx, 1.0), words)
