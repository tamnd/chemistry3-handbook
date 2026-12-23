"""S14, Chapter 4, fig:shr-three-views-water-molecule. A glass of water, some of its molecules, and the drawing of one."""

from _s14_04 import WATER, Inset, draw
from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

BLUE = "#7DB7DE"


@figure("s14-04-three-views-water-molecule", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of water. What you see: a glass that is two thirds full. What the particles do: bent molecules of one red ball "
            "and two white balls, close together with no order. What the symbols say: O with two lone pairs and two lines to H.")
def water(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.polygon([(2.72, 1.3), (7.28, 1.3), (7.72, 6.7), (2.28, 6.7)], fill=tint(BLUE, 0.6), color="none", width=0)
    see.path([(2.28, 6.7), (7.72, 6.7)], color="#4B8DB8", width=0.9)
    see.path([(1.95, 8.9), (2.6, 1.0), (7.4, 1.0), (8.05, 8.9)], width=1.4)
    for k, (x, y) in enumerate((1.6 + 2.25 * i + (0.55 if j % 2 else 0), 1.7 + 2.15 * j) for j in range(4) for i in range(4) if i < 3 or j % 2 == 0):
        ch.molecule(do, (x + 0.12 * (k * 5 % 3 - 1), y + 0.1 * (k * 7 % 3 - 1)), "H2O", r=0.58, turn=(k * 137) % 360, show="none")
    draw(Inset(symbols, (5, 5.6), 3.1), WATER, bond=1.15)
    symbols.label((5, 1.6), r"6 + 1 + 1 = 8", pos="center")
