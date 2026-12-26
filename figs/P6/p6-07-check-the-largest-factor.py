"""P6, Chapter 7, fig:keq-check-factor. The five parts of the constant and what can go wrong in each."""

from _p6_07 import ENERGY, FULL, GREY, MANY, SMALL, STORE, WAY, page, words

from chb.figlib import figure

ROWS = (("mass", "180.9", "masses of the nuclei", "less than 0.1 \\%", WAY),
        ("HI, twice", "76.5$^2$", "stretching bond", "1 \\%", MANY),
        ("H$_2$", "1/4.10", "short formula too low", "4 \\%", STORE),
        ("I$_2$", "1/18,380", "a 2 for equal ends; no spring", "1 \\%; factor 2 if forgotten", STORE),
        ("floor", "4.06", "a heat, in the exponent", "4 \\% for 0.2 kJ/mol; 40 \\% for 2 kJ/mol", ENERGY))


@figure("p6-07-check-the-largest-factor", size=(FULL, 2.4), kind="drawing",
        alt="A table with five rows. Mass 180.9, less than 0.1 percent wrong. HI 76.5 squared, 1 percent. H2 one over 4.10, 4 percent with the short "
            "formula. I2 one over 18,380, 1 percent, or a factor 2 if the symmetry is forgotten. Floor 4.06, 4 percent for 0.2 "
            "kilojoule per mole and 40 percent for 2.")
def f(c):
    page(c, FULL, 2.4)
    xs = (0.2, 2.1, 3.85, 7.95)
    for x, s in zip(xs, ("part", "factor", "what can go wrong", "$K$ may be wrong by")):
        words(c, x, 5.65, s, pos="right", size=SMALL, color=GREY)
    c.segment((0.2, 5.3), (13.2, 5.3), width=0.9)
    for i, (*row, color) in enumerate(ROWS):
        y = 4.8 - 0.93 * i
        for x, s in zip(xs, row):
            if x < 4:
                words(c, x, y, s, pos="right", color=color)
            else:
                words(c, x, y, s, pos="right", size=SMALL)
        c.segment((0.2, y - 0.46), (13.2, y - 0.46), color=GREY, width=0.4)
