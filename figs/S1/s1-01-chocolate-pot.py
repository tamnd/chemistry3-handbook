"""S1, Chapter 1, fig:cho-chocolate-pot. Hot tea in the chocolate pot: it goes soft and sinks down."""

from _s1 import Art, page, pot, puddle, shadow, soft, strip
from _s1_01 import TEA, TEA_EDGE, TOP, look_on, pour

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-01-chocolate-pot", size=(FULL, 2.3), kind="story",
        alt="Three pictures. One: hot tea runs from a steel pot into the chocolate pot. Two: the chocolate pot is soft and wide, and its spout hangs down. Teddy opens his mouth. "
            "Three: the pot is a flat brown heap, and the tea runs over the table. Teddy is sad.")
def chocolate_pot(c):
    page(c, FULL, 2.3)

    def bear(k, b):
        if k:
            look_on(c, (b[0] + b[2]) / 2 + 0.2, 1.1 if k == 1 else 1.0, "o" if k == 1 else "sad", 0.62)

    for n, (x0, _, x1, _) in enumerate(strip(c, 3, FULL, 2.3, top=TOP, behind=bear)):
        a = Art(c, ((x0 + x1) / 2 - (0.4 if n == 0 else 0.0), 0.62), 0.68)
        if n == 0:
            shadow(a, 1.9, 0.03)
            pot(a, "chocolate", lid=False)
            pour(a, (x1 - a.at[0]) / a.s)
        elif n == 1:
            shadow(a, 2.1, 0.03)
            pot(a.sub(warp=soft(0.45)), "chocolate")
        else:
            puddle(a, 2.6, TEA, TEA_EDGE, y=0.05)
            pot(a.sub(warp=soft(1.0)), "chocolate")
