"""S1, Chapter 8, fig:bnd-problem-before-after. Join a thing with what it looks like after a move."""

from _s1 import INK, Art, box, number, page
from _s1_08 import clay_ball, paper_ball, sheet, snake

from chb.figlib import FULL, figure

COLOURS = "real"


def wire(a, pts):
    a.stroke(pts, "#7C421C", 7.0)
    a.stroke(pts, "#D9905B", 4.6)


LEFT = (lambda a: sheet(a.sub((0, 0.05)), 1.4, 1.95), lambda a: snake(a.sub((0, 0.45), 1.15)), lambda a: wire(a, [(-1.9, 1.0), (0, 1.0), (1.9, 1.0)]))
RIGHT = (lambda a: clay_ball(a.sub((0, 0.15)), 0.88), lambda a: wire(a, [(-1.7, 0.4), (-1.1, 1.7), (-0.3, 0.45), (0.4, 1.7), (1.1, 0.5), (1.7, 1.5)]), lambda a: paper_ball(a.sub((0, 0.1)), 0.85, 0.5))


@figure("s1-08-problem-before-after", size=(FULL, 3.0), kind="drawing",
        alt="On the left three things: one, a sheet of paper; two, a clay snake; three, a straight piece of wire. On the right three things: A, a ball of clay; B, a bent piece of wire; C, a ball of paper.")
def before_after(c):
    page(c, FULL, 3.0)
    for k in range(3):
        y = 0.05 + 2.54 * (2 - k)
        for x, f in ((0.05, LEFT[k]), (7.76, RIGHT[k])):
            Art(c).shape(box(x, y, x + 5.65, y + 2.4, 0.25), "#FFF6E3" if x < 1 else "#E6F1E4", "#C9B99C", 1.0)
            f(Art(c, (x + 3.2, y + 0.15)))
        number(c, (0.6, y + 1.85), k + 1)
        c.circle((8.31, y + 1.85), 0.36, fill=INK, color=None)
        c.text((8.31, y + 1.85), r"\textbf{" + "ABC"[k] + "}", color="white", size="Large")
