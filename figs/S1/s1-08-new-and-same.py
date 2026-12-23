"""S1, Chapter 8, fig:bnd-new-and-same. The shape is new, and the material is the same: a cup and a clay snake."""

from _s1 import Art, box, page
from _s1_08 import arrow, clay_ball, paper_cup, pieces, snake

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-new-and-same", size=(FULL, 2.7), kind="drawing",
        alt="Two rows. Row one: an arrow goes from a paper cup to its pieces. New: the shape. The same: paper. Row two: an arrow goes from a clay snake to a ball of clay. New: the shape. The same: clay.")
def new_and_same(c):
    page(c, FULL, 2.7)
    a = Art(c)
    for k, material in enumerate(("paper", "clay")):
        y = 0.05 + 3.42 * (1 - k)
        a.shape(box(0.05, y, 13.41, y + 3.3, 0.25), "#FFF6E3", "#C9B99C", 1.0)
        for x, w, fill, words in ((0, 0, "#FFE38A", ("new:", "the shape")), (0, 1, "#CFE6CB", ("the same:", material))):
            b = y + 1.7 - 1.52 * w
            a.shape(box(8.75 + x, b, 13.2, b + 1.42, 0.15), fill, None)
            a.word((10.98, b + 1.02), words[0])
            a.word((10.98, b + 0.42), r"\textbf{" + words[1] + "}")
        arrow(a, [(3.95, y + 1.65), (4.95, y + 1.65)], width=4.0, head=0.3)
        if k == 0:
            paper_cup(Art(c, (2.1, y + 0.5), 1.15))
            pieces(Art(c, (6.75, y + 1.0), 1.0))
        else:
            snake(Art(c, (2.05, y + 1.1), 1.0))
            clay_ball(Art(c, (6.75, y + 0.75)), 0.95)
