"""S2, Front matter, fig:s2-one-spread. Two open pages of the book with four numbers for the adult."""

import numpy as np
from _s2 import box, number, page, pool, rim, the_sun
from _s2_00 import INK, Art

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-00-one-spread", size=(FULL, 3.0), kind="drawing",
        alt="An open book. On the left page number 1 is a line with a question, Where is it now? Number 2 is a large picture of a puddle in a yard "
            "under the Sun. On the right page number 3 is a block of lines of text, and number 4 is a box at the foot of the page with the words Ask "
            "and Do not say.")
def one_spread(c):
    page(c, FULL, 3.0)
    a = Art(c)
    a.shape(box(0.25, 0.1, 13.2, 7.0, 0.2), "#3D66A8", "#22406E", 1.3)
    for d in (-1, 1):
        a.shape(np.array([(6.73, 0.35), (6.73 + 6.2 * d, 0.45), (6.73 + 6.2 * d, 7.25), (6.73, 7.1)]), "#FFFDF8", INK, 1.2)
    a.stroke([(6.73, 0.35), (6.73, 7.1)], "#B9B3A6", 3.0, soft=False)
    c.text((1.7, 6.45), "Where is it now?", pos="right", size="Large", color=INK)
    a.shape(box(1.6, 1.0, 6.2, 5.7, 0.2), "#E4F3FA", None)
    a.shape(box(1.6, 1.0, 6.2, 3.1, 0.2), "#E6D3AB", None)
    a.shape(box(1.6, 1.0, 6.2, 5.7, 0.2), "none", "#C9B99C", 1.1)
    the_sun(Art(c, (5.2, 4.75), 0.6))
    pool(Art(c, (3.75, 1.95), 1.15), rim(1.2))


    def lines(x0, x1, ys, width=3.0):
        for y in ys:
            a.stroke([(x0, y), (x1, y)], "#8A8F99", width, soft=False)


    lines(8.2, 12.4, (6.4, 5.9, 5.4, 4.9))
    lines(8.2, 11.0, (4.4,))
    a.shape(box(8.1, 1.0, 12.5, 3.3, 0.15), "#EAF1FB", "#3F78B5", 1.4)
    for y, w, x in ((2.65, "Ask:", 9.35), (1.65, "Do not say:", 10.75)):
        c.text((8.35, y), w, pos="right", size="large", color=INK)
        lines(x, 12.2, (y - 0.08,), 2.4)
    for p, n in (((1.1, 6.45), 1), ((1.1, 3.4), 2), ((7.55, 5.65), 3), ((7.55, 2.15), 4)):
        number(c, p, n)
