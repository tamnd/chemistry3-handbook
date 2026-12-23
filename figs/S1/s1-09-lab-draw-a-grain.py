"""S1, Chapter 9, fig:grn-lab-draw-a-grain. Three empty rings for the lab."""

from _s1 import Art, oval, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-lab-draw-a-grain", size=(FULL, 2.3), kind="drawing",
        alt="Three empty rings in a row, each as large as a hand lens, with the words salt, sugar and sand. The child draws one grain in each ring.")
def lab_draw_a_grain(c):
    page(c, FULL, 2.3)
    for k, what in enumerate(("salt", "sugar", "sand")):
        x = 2.25 + 4.48 * k
        Art(c).shape(oval((x, 3.45), 2.05, 2.05, n=90), "#FFFFFF", "#8FB2DE", 4.0)
        Art(c).word((x, 0.75), what)
