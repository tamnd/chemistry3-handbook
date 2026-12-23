"""S2, Chapter 3, fig:bck-one-cup-three-pots. The same water in a cup, a bowl, a box and a jug."""

from _s2 import Art, page, strip
from _s2_03 import pot, small
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-one-cup-three-pots", size=(FULL, 2.0), kind="drawing",
        alt="Four pictures. One: a small clear cup is full of water. Two: the water lies low and round in a bowl, and the empty cup stands behind it. Three: the "
            "water lies long and flat in a box. Four: the water stands high in a thin jug with a handle. In each pot the top of the water is flat.")
def one_cup_three_pots(c):
    page(c, FULL, 2.0)
    for k, (x0, y0, x1, _) in enumerate(strip(c, 4, FULL, 2.0, top=1.7)):
        x, y = (x0 + x1) / 2, y0 + 0.75
        if k == 0:
            small(Art(c, (x, y), 1.5), True)
            continue
        small(Art(c, (x1 - 0.62, y0 + 1.2), 0.8), False)
        if k == 3:
            j = Art(c, (x - 0.05, y), 1.15)
            j.stroke([(-0.5, 1.75), (-1.0, 1.6), (-0.98, 0.75), (-0.48, 0.55)], "#8A6A1E", 3.4)
            pot(j, "cup")
        else:
            pot(Art(c, (x, y), 0.88), "bowl" if k == 1 else "box")
