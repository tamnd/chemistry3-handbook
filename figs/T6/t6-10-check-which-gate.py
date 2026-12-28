"""T6, Chapter 10, section 1. Check question: three drops."""

# names
from _t6 import GREY, page, plot, says, words
from _t6_10 import solid, step, water

from chb.figlib import FULL, figure
# end

H = 2.9


@figure("t6-10-check-which-gate", size=(FULL, H), kind="graph",
        alt="Three small graphs named P, Q and R. In each a line of concentration crosses the same film from the same height. In P it falls to 0.9, in Q to 0.5 and in R to 0.05.")
def way(c):
    page(c, FULL, H)
    for k, (name, low) in enumerate((("P", 0.9), ("Q", 0.5), ("R", 0.05))):
        x = 1.2 + 4.35 * k
        at = plot(c, (x, 1.3, x + 2.7, 5.8), (-0.6, 1.0), (0, 1.1), (), (0, 1), "", "concentration" if k == 0 else "")
        x0, y0 = at(0, 0)
        x1, y1 = at(1, 1.1)
        water(c, x0, y0, x1, y1, share=0.85, colour=GREY)
        solid(c, x1, y0, x1 + 0.4, y1)
        step(c, at, 1, low)
        words(c, x + 1.5, 6.75, name)
        words(c, x + 1.85, 0.98, "film", colour="mutedtext")
    says(c, 13.35, 0.35, "model")
