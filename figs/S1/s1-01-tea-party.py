"""S1, Chapter 1, fig:cho-tea-party. Teddy shows four silly pots, and the grandfather brings the tea."""

from _s1 import MATERIALS, TEA, Art, box, ground, hand, oval, page, person, pot, shadow, steam, table, teddy, tube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-01-tea-party", size=(FULL, 3.6), kind="story",
        alt="A kitchen. Four teapots stand on a table: one of brown chocolate, one of white paper, one of pink wool, one of clear ice. Teddy stands behind them in a cook's "
            "hat, with his arms wide. Mai and Sam look at the pots with open mouths. The grandfather comes with a steel pot full of hot tea.")
def tea_party(c):
    page(c, FULL, 3.6)
    ground(c, 0, 0, 13.46, 9.14)
    a = Art(c)
    a.shape(box(5.0, 6.6, 8.2, 8.9, 0.1), "#BFE3F5", "#9A6A3A", 2.4)          # the window
    a.stroke([(6.6, 6.6), (6.6, 8.9)], "#9A6A3A", 2.0, soft=False)
    person(c, "mai", (1.8, 0.75), 0.74, left=(-1.15, 2.6), right=(1.05, 4.3), mood="o", look=(1, -0.6))
    person(c, "sam", (4.2, 0.7), 0.74, left=(-0.9, 2.4), right=(0.9, 2.4), mood="o", look=(0.6, -0.8))
    teddy(c, (6.95, 2.7), 0.74, left=(-1.75, 2.9), right=(1.6, 3.1), hat=True)
    g = person(c, "grandfather", (11.5, 0.55), 0.74, left=(-1.05, 2.75), right=(1.0, 2.2), look=(-1, -0.4))
    k = g.sub((-1.6, 2.5), 0.5, flip=True)
    pot(k, "metal")
    steam(k, (2.35, 2.3), 2, 1.0)
    hand(g, "grandfather", (-0.52, 2.95))
    table(c, 0.1, 13.36, 3.45, 2.85)
    for x, m in ((1.85, "chocolate"), (5.1, "paper"), (8.35, "wool"), (11.6, "ice")):
        p = Art(c, (x, 1.3), 0.66)
        shadow(p, 2.0, 0.05)
        pot(p, m)
