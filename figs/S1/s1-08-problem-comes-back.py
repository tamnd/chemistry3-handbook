"""S1, Chapter 8, fig:bnd-problem-comes-back. Six things to squash: a sponge, paper, a soft ball, clay, a pillow, a paper cup."""

from _s1 import Art, box, page
from _s1_03 import cushion
from _s1_08 import ball, clay_ball, paper_cup, sheet, sponge

from chb.figlib import FULL, figure

COLOURS = "real"
SIX = (lambda a: sponge(a.sub((0, 0.4))), lambda a: sheet(a, 1.6, 2.0), lambda a: ball(a.sub((0, 0.2))), lambda a: clay_ball(a.sub((0, 0.25))), lambda a: cushion(a.sub((0, 0.35), 1.05)),
       lambda a: paper_cup(a.sub((0, 0.05), 0.95)))


@figure("s1-08-problem-comes-back", size=(FULL, 2.15), kind="drawing",
        alt="Six cards: a yellow sponge, a sheet of paper, a soft ball, a ball of brown clay, a pillow and a white paper cup.")
def six(c):
    page(c, FULL, 2.15)
    for k, f in enumerate(SIX):
        x, y = 0.05 + 4.5 * (k % 3), 2.76 * (1 - k // 3)
        Art(c).shape(box(x, y + 0.05, x + 4.35, y + 2.6, 0.25), "#FFFFFF", "#C9B99C", 1.2)
        f(Art(c, (x + 2.17, y + 0.28)))
