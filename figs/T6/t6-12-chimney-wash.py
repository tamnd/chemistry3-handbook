"""T6, Chapter 12, Section 12.6. A wash with a loop."""

from _t6 import A, GREY, LINE, MADE, STEEL, TANK, mol, page, rect, says, scatter, tint, words
from _t6_12 import SKIN, liquid, star

from chb.figlib import BACK, FILL, FULL, MARK, figure

H = 3.35


@figure("t6-12-chimney-wash", size=(FULL, H), kind="drawing",
        alt="Two towers joined by a loop. In the first tower gas from a chimney goes up and liquid runs down over a packing. The liquid goes to the second tower, where heat sets the gas free, and comes back. A circle on the packing leads to an enlarged piece of film: the gas molecules react in a layer beside the skin, and the rest of the film is full of partners.")
def way(c):
    page(c, FULL, H)
    for x, name in ((1.6, "the wash"), (5.3, "giving back")):
        words(c, x, 8.1, name)
        rect(c, x - 0.75, 1.6, x + 0.75, 7.0, colour=LINE, width=1.8)
        rect(c, x - 0.68, 2.7, x + 0.68, 5.9, colour=None, width=0, fill=tint(STEEL, 0.75), layer=BACK)
        for j in range(8):
            for s in (-1, 1):
                c.segment((x - 0.68, 2.7 + 0.4 * j + (0.4 if s < 0 else 0)), (x + 0.68, 2.7 + 0.4 * j + (0 if s < 0 else 0.4)), color=TANK, width=0.9)
        rect(c, x - 0.73, 1.63, x + 0.73, 2.1, colour=None, width=0, fill=tint(TANK, 0.55), layer=FILL)
    # the gas
    c.arrow((0.05, 2.4), (0.8, 2.4), color=GREY, width=2.0)
    words(c, 0.1, 1.0, ["gas of", "a chimney"], pos="right", colour="mutedtext")
    c.arrow((1.6, 7.0), (1.6, 7.75), color=GREY, width=2.0)
    c.arrow((5.3, 7.0), (5.3, 7.75), color=A, width=2.0)
    words(c, 5.5, 7.4, r"$\mathrm{CO_2}$", pos="right", colour=A)
    # the loop
    c.path([(2.35, 1.85), (3.15, 1.85), (3.15, 6.45), (4.5, 6.45)], color=TANK, width=1.8, arrow="->")
    c.path([(4.55, 1.85), (3.75, 1.85), (3.75, 5.9)], color=TANK, width=1.8)
    c.path([(3.75, 5.9), (3.75, 6.9), (2.4, 6.9)], color=TANK, width=1.8, arrow="->")
    words(c, 3.45, 1.35, "the liquid", colour=TANK)
    c.path([(6.05, 1.75), (6.3, 1.9), (6.5, 1.6), (6.75, 1.85), (7.0, 1.7)], color=MADE, width=1.8)
    words(c, 6.5, 1.2, "heat", colour=MADE)
    # the enlarged film
    c.circle((2.05, 4.3), 0.22, color=LINE, width=1.4, layer=MARK)
    c.segment((2.2, 4.46), (7.6, 7.0), color=LINE, width=0.7, dash="dashed")
    c.segment((2.2, 4.14), (7.6, 2.0), color=LINE, width=0.7, dash="dashed")
    rect(c, 7.6, 2.0, 13.3, 7.0, colour=LINE, width=1.2)
    liquid(c, 9.0, 2.0, 12.7, 7.0, share=0.8)
    rect(c, 9.0, 2.0, 9.5, 7.0, colour=None, width=0, fill=tint("#2B7A3D", 0.75), layer=FILL)
    rect(c, 12.7, 2.0, 13.3, 7.0, colour=LINE, width=0.8, fill=STEEL)
    c.segment((9.0, 2.0), (9.0, 7.0), color=SKIN, width=2.2)
    for x, y in ((7.9, 2.6), (8.5, 3.2), (8.0, 4.0), (8.6, 4.7), (7.95, 5.4), (8.5, 6.1), (8.05, 6.6)):
        mol(c, x, y, "A", 0.1)
    for y in (2.4, 3.1, 3.7, 4.4, 5.1, 5.8, 6.5):
        star(c, 9.24, y, r=0.14)
    for x, y in scatter(34, 9.6, 2.1, 12.6, 6.9, 0.18, seed=7):
        mol(c, x, y, "B", 0.1)
    words(c, 8.3, 7.4, "gas")
    words(c, 10.9, 7.4, "film of liquid")
    words(c, 13.4, 7.4, "metal", pos="left")
    words(c, 7.6, 1.6, "The reaction sits in a layer at the skin.", pos="right", colour="#2B7A3D")
    mol(c, 7.75, 1.1, "A", 0.1)
    words(c, 7.9, 1.1, "the gas", pos="right")
    mol(c, 9.6, 1.1, "B", 0.1)
    words(c, 9.75, 1.1, "partner", pos="right")
    star(c, 11.45, 1.1, r=0.14)
    words(c, 11.65, 1.1, "caught", pos="right")
    says(c, 13.35, 0.35, "drawn, not to scale")
