"""P5, Chapter 2, fig:jmp-summary-map. From the field of the light to a rule, and from a rule back to a weak line."""

from _p5_02 import FULL, GREY, JUMP, RIGHT, SHAKE, figure, page
from _p5_ideas import box, link

H = 2.9


@figure("p5-02-summary-map", size=(FULL, H), kind="drawing",
        alt="Six boxes in a ring. The field of the light pulls at a charge that swings. A mixture of two states gives this swing. Its size is the transition dipole. When its area is zero there is a rule. When the model is not perfect the rule gives a weak line. The dipole also gives the strength and the life.")
def draw(c):
    page(c, FULL, H)
    a = box(c, 1.75, 6.1, 3.1, 1.1, ["the field", "of the light"], SHAKE)
    b = box(c, 6.7, 6.1, 3.1, 1.1, ["a charge", "that swings"], SHAKE)
    d = box(c, 11.6, 6.1, 3.1, 1.1, ["the transition", "dipole"], JUMP, strong=True)
    e = box(c, 11.6, 3.4, 3.1, 1.1, ["strength", "and life"], JUMP)
    g = box(c, 6.7, 1.1, 3.1, 1.1, ["a rule:", "a list of zeros"], RIGHT, strong=True)
    h = box(c, 1.75, 1.1, 3.1, 1.1, ["a line that", "is weak"], GREY)
    link(c, a, b, "pulls at")
    link(c, b, d, "a mixture")
    link(c, d, e, "squared", side=1)
    link(c, d, g, "the area is zero", side=-1)
    link(c, g, h, "a small rest", side=-1)
