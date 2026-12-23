"""S2, Chapter 9, fig:drp-hill-with-numbers. The hill of one drop, of five drops and of ten drops, from the side."""

from _s2 import CM, Art, box, page
from _s2_09 import BAKING, BAKING_LINE, drops_hill

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-hill-with-numbers", size=(FULL, 1.75), kind="drawing",
        alt="Three hills of water on baking paper, from the side, with the numbers 1, 5 and 10. The hill of five drops is about twice as wide as the hill of one drop, and only a little "
            "higher. The hill of ten drops is still wider, and hardly higher.")
def hill_with_numbers(c):
    page(c, FULL, 1.75)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, CM * 1.75 - 0.05, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    a.shape(box(0.5, 1.45, 12.96, 1.75, 0.08), BAKING, BAKING_LINE, 1.4)
    for x, n in ((2.0, 1), (5.75, 5), (10.35, 10)):
        drops_hill(Art(c, (x, 1.76)), n, 0.31)
        a.word((x, 0.75), rf"\textbf{{{n}}}", "Large")
