"""B3, Chapter 10, fig:swi-one-in-a-cell. One molecule in 1 fL and one in a tenth of a millilitre: 1.66 nmol/L and 1.66e-20 mol/L."""

import math

from _b3 import page
from _b3_01 import cell, words
from _b3_10 import BRAKE, dot
from chb.figlib import FULL, figure


@figure("b3-10-one-in-a-cell", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="On the left a cell with one dot, 1.7 nanomoles in a litre. On the right a drop with one dot, 1.7 times ten to the minus twenty moles in a litre.")
def one_in_a_cell(c):
    page(c, FULL, 2.3)
    cell(c, 3.4, 3.7, 4.2, 1.9)
    dot(c, (4.1, 3.9), BRAKE, 0.13)
    words(c, 3.4, 2.25, "a cell of 1 fL")
    c.text((3.4, 1.4), r"1.7 nmol/L")
    pts = []
    for k in range(80):
        a = 2 * math.pi * k / 80
        pts.append((10.0 + 1.35 * math.sin(a) * (1 - 0.42 * max(0.0, math.cos(a)) ** 1.6), 3.75 + 1.45 * math.cos(a) + (0.35 * max(0.0, math.cos(a)) ** 6)))
    c.polygon(pts, fill="#E1F0F9", color="#7FB0D3", width=1.4)
    dot(c, (10.45, 3.5), BRAKE, 0.05)
    words(c, 10.0, 1.95, "a drop of a tenth of a millilitre")
    c.text((10.0, 1.1), r"$1.7 \times 10^{-20}$ mol/L")
    words(c, 6.75, 0.35, "The dot is drawn much too large in both.", colour="mutedtext")
