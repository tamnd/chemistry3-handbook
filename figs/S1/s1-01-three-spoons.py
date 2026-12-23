"""S1, Chapter 1, fig:cho-three-spoons. One thing, three materials."""

from _s1 import Art, box, page, spoon

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-01-three-spoons", size=(FULL, 2.2), kind="drawing",
        alt="Three spoons of the same shape and size. The first is of wood, brown with grain. The second is of metal, grey with a white shine. The third is of plastic, red with "
            "light dots.")
def three_spoons(c):
    page(c, FULL, 2.2)
    for k, m in enumerate(("wood", "metal", "plastic")):
        x = 2.25 + 4.48 * k
        Art(c).shape(box(x - 2.1, 0.05, x + 2.1, 5.53, 0.3), "#FFF6E3", "#C9B99C", 1.0)
        spoon(Art(c, (x, 1.12), 0.99), m)
        Art(c).word((x, 0.62), m)
