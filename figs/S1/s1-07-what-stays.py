"""S1, Chapter 7, fig:stk-what-stays. The heap after the crane."""

from _s1 import Art, box, page, shadow
from _s1_07 import STAYS, piece

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = {"tyre": "rubber", "chair": "wood", "aluminium": "aluminium", "ball": "plastic"}


@figure("s1-07-what-stays", size=(FULL, 1.75), kind="drawing",
        alt="Four things on the ground, each with the word of its material: a tyre, rubber. A chair, wood. A can with a round sign, aluminium. A ball, plastic.")
def what_stays(c):
    page(c, FULL, 1.75)
    Art(c).shape(box(0.05, 0.05, 13.41, 4.4, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    for k, (name, _, _, _) in enumerate(STAYS):
        x = 1.8 + 3.3 * k
        shadow(Art(c, (x, 1.3)), 1.1)
        piece(c, name, (x, 1.3), 1.12)
        Art(c).word((x, 0.65), WORDS[name])
