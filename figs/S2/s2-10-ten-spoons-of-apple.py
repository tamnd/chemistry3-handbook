"""S2, Chapter 10, fig:wtr-ten-spoons-of-apple. Ten spoons of apple; the part that is water is blue."""

from _s2 import Art, apple, box, oval, page, spoon
from _s2_10 import filled

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-ten-spoons-of-apple", size=(FULL, 3.0), kind="drawing",
        alt="An apple, and beside it ten equal spoons in two rows. Eight spoons are blue up to the edge. The ninth spoon is blue up to a little more than "
            "half. The last spoon has no blue.")
def ten_spoons_of_apple(c):
    page(c, FULL, 3.0)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.4, 2.54 * 3.0 - 0.05, 0.3), "#FFFFFF", "#C9B99C", 1.0)
    apple(Art(c, (1.75, 2.75), 1.45))
    for n in range(10):
        q = Art(c, (4.35 + 2.0 * (n % 5), 3.95 if n < 5 else 0.4), 0.8)
        spoon(q, "metal")
        q.shape(oval((0, 3.22), 0.5, 0.68), "#FBF1CE", "#C9A968", 1.0)
        filled(q, (0, 3.22), 0.5, 0.68, 1.0 if n < 8 else 0.58 if n == 8 else 0.0)
