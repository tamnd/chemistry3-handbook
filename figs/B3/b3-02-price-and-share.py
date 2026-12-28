"""B3, Chapter 2, fig:dhm-price-and-share. The share of errors in equilibrium against the price of the wrong pair at 37 degrees C. The mark of the cell is one error in 1000 generations of E. coli with 4.6 million pairs (Niccum 2018). The moving figure is interactive/slide-the-price."""

import math

from _b3 import DNA, PROTEIN, WRONG, page, tint
from _b3_01 import words
from _b3_02_price import RT, frame, share
from chb.figlib import FULL, figure


@figure("b3-02-price-and-share", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A straight line falls over a logarithmic axis, from one half at no price to one in ten billion at 59 kilojoules per mole. A band from 8 to 24 marks what a wrong pair costs. A mark at 57, far to the right of the band, is what a cell reaches.")
def price_and_share(c):
    page(c, FULL, 3.3)
    c.polygon([(1.6 + 11.5 * p / 60, y) for p, y in ((8, 1.3), (24, 1.3), (24, 7.2), (8, 7.2))], fill=tint(PROTEIN, 0.82), color=None)
    at = frame(c, 1.3, 5.9, (0, 60), 10, [0, 10, 20, 30, 40, 50, 60])
    words(c, at(16, 0)[0], 2.35, "a wrong pair", colour=PROTEIN)
    words(c, at(16, 0)[0], 1.95, "in a helix", colour=PROTEIN)
    for price, text in ((8, "1 in 22"), (24, "1 in 11,000")):
        p = at(price, math.log10(share(price)))
        c.circle(p, 0.1, fill="white", color=DNA, width=1.6)
        words(c, p[0] + 0.2, p[1] + 0.2, text, "right", DNA)
    cell = 1e-3 / 4.64e6
    need = RT * math.log(1 / cell)
    if not 56.5 < need < 58:
        raise ValueError(f"the cell needs {need} kJ/mol")
    p = at(need, math.log10(cell))
    c.segment(p, at(need, -7.4), color=WRONG, width=1.0, dash="dashed")
    c.circle(p, 0.12, fill=WRONG, color="white", width=0.8)
    words(c, p[0] + 0.25, at(0, -6.6)[1], r"what \textit{E. coli} reaches", "left", WRONG)
    words(c, p[0] + 0.25, at(0, -7.2)[1], "in one copying", "left", WRONG)
    words(c, 13.1, 0.45, "price of the wrong pair, kJ/mol", "left")
