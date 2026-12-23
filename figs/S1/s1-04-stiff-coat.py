"""S1, Chapter 4, fig:wet-stiff-coat. Teddy in a coat of metal. It rains, and he cannot bend his arms."""

from _s1 import Art, box, drop, page, person, teddy
from _s1_04 import coat, outside, rain, raincoat

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-stiff-coat", size=(FULL, 3.4), kind="story",
        alt="It rains. Teddy wears a stiff coat of grey metal, and drops run off it. His arms stand out straight on both sides. Behind him is a bench, and he cannot sit down on it. Sam and Mai stand beside him in yellow raincoats and look at him.")
def stiff_coat(c):
    page(c, FULL, 3.4)
    outside(c, 13.46, 8.63, 2.4)
    b = Art(c)
    for x in (0.9, 6.9):
        b.made(box(x, 0.95, x + 0.35, 2.7, 0.05), "wood", 90)
    for y in (2.55, 3.35, 4.0):
        b.made(box(0.6, y, 7.6, y + 0.45, 0.06), "wood", 0, seed=int(9 * y))
    rain(c, 0.4, 13.2, 1.4, 7.9, dry=((1.5, 0.4, 6.9, 6.6), (7.9, 0.2, 13.2, 5.6)))
    hands = ((-2.55, 2.5), (2.55, 2.5))
    t = teddy(c, (4.15, 0.95), 1.05, left=hands[0], right=hands[1], mood="o", sit=False)
    coat(t, "metal", *hands)
    for x, y in ((-1.9, 1.75), (1.95, 1.8), (-1.45, 0.3), (1.5, 0.25)):
        drop(t, (x, y), 0.1)
    for who, x in (("sam", 9.0), ("mai", 11.7)):
        p = person(c, who, (x, 0.45), 0.7, left=(-1.0, 1.9), right=(1.0, 1.9), look=(-1, 0.1), mood="o" if who == "mai" else "smile")
        raincoat(p, (-1.0, 1.9), (1.0, 1.9))
