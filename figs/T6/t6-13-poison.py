"""T6, Chapter 13, section 2. Ten places and sulfur."""

from _t6 import LINE, STEEL, mol, page, rect, says, tint, words
from _t6_13 import sulfur

from chb.figlib import FULL, figure

H = 2.3


@figure("t6-13-poison", size=(FULL, H), kind="particles",
        alt="Two metal surfaces with ten working places each. On the left violet molecules come to the places, and ochre ones leave. On the right six places hold a yellow atom of sulfur, and only four are left for the molecules.")
def draw(c):
    page(c, FULL, H)
    for x0, title, taken in ((0.2, "a clean gas", ()), (6.95, "a gas with traces of sulfur", (0, 2, 3, 5, 8, 9))):
        words(c, x0 + 3.1, 5.35, title)
        rect(c, x0, 0.75, x0 + 6.2, 1.85, colour=None, width=0, fill=tint(STEEL, 0.35))
        words(c, x0 + 3.1, 1.2, "metal")
        for k in range(10):
            x = x0 + 0.4 + 0.6 * k
            c.path([(x - 0.24, 2.1), (x - 0.17, 1.82), (x + 0.17, 1.82), (x + 0.24, 2.1)], color=LINE, width=1.4)
            if k in taken:
                sulfur(c, x, 2.12, 0.24)
            elif k % 2 == 1 or taken:
                mol(c, x, 2.05, "A" if k % 4 != 3 else "B", 0.15)
        for x, y, kind in ((0.7, 4.3, "A"), (1.9, 3.6, "B"), (3.0, 4.5, "A"), (4.0, 3.5, "B"), (5.2, 4.2, "A"), (5.8, 3.4, "B"), (2.4, 2.95, "A"), (0.9, 3.2, "B")) if not taken else ((0.7, 4.3, "A"), (1.9, 3.7, "A"), (3.0, 4.5, "A"), (3.5, 3.4, "B"), (5.2, 4.2, "A"), (5.8, 3.3, "A"), (2.5, 3.0, "A")):
            mol(c, x0 + x, y, kind, 0.15)
    sulfur(c, 11.35, 3.2, 0.24)
    c.arrow((11.35, 2.9), (11.35, 2.45), color=LINE, width=1.2)
    says(c, 13.35, 0.2, "drawn, not to scale")
