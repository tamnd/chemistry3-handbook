"""P3, Chapter 10, fig:mix-three-views-solution. One ideal mixture: the glass, the molecules, the levels."""

import math

from _p3 import GIBBS
from _p3_10 import FIRST, SECOND, R, ball, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

FALL = R * 298.15 * math.log(2) / 1000
assert round(FALL, 2) == 1.72
ROWS = ("ABBABA", "BABAAB", "ABABBA", "BAABAB")


@figure("p3-10-three-views-solution", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of an ideal mixture with half A and half B. What you see: one clear liquid in a glass. What the particles do: brown and blue molecules in "
            "no order, twelve of each. What the symbols say: the levels of the chemical potential of A and of B, each 1.72 kilojoules per mole below its pure "
            "liquid.")
def three_views_solution(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.path([(2.6, 1.0), (7.4, 1.0), (7.7, 5.6), (2.3, 5.6)], closed=True, color=None, fill=tint(SECOND, 0.8))
    see.segment((2.3, 5.6), (7.7, 5.6), color=SECOND, width=0.9)
    see.path([(2.15, 7.9), (2.6, 1.0), (7.4, 1.0), (7.85, 7.9)], width=1.3)
    see.text((5, 3.4), "one liquid")
    for j, row in enumerate(ROWS):
        for i, s in enumerate(row):
            ball(do, (1.05 + 1.58 * i, 1.5 + 1.95 * j), FIRST if s == "A" else SECOND, 0.7, s)
    symbols.path([(0.7, 0.7), (0.7, 8.0)], arrow="->", width=0.9)
    symbols.label((0.9, 8.2), r"\mu", pos="right")
    for x0, pure, colour, name in ((1.4, 7.0, FIRST, "A"), (5.7, 5.2, SECOND, "B")):
        low = pure - 3.0
        symbols.segment((x0, pure), (x0 + 3.6, pure), color="ink", width=1.0, dash="dashed")
        symbols.segment((x0, low), (x0 + 3.6, low), color=GIBBS, width=2.2)
        symbols.arrow((x0 + 0.6, pure - 0.1), (x0 + 0.6, low + 0.15), color=GIBBS, width=1.0)
        symbols.text((x0 + 0.75, pure - 1.5), "1.72", pos="right", color=GIBBS)
        symbols.text((x0 + 1.8, pure + 0.15), rf"pure {name}", pos="above", color=colour)
        symbols.text((x0 + 1.8, low - 0.15), "mixed", pos="below")
