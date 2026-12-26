"""F6, Chapter 4, fig:phg-how-much. The bar of tin and the phlogiston without weight that would have to be in it, as two cubes to one scale."""

from _f6_04 import FULL, GREY, METAL, WOOD, figure, marks, page, say, tint


TIN, PHLOGISTON = 38 * 30.6 / 7.3, 1000 * 7 * 30.6 / 1.2       # cubic centimetres
BIG = 4.9                                                       # the side of the large cube on the page
SMALL = BIG * (160 / 180000) ** (1 / 3)
assert round(TIN, -1) == 160 and round(PHLOGISTON, -4) == 180000 and 10 < BIG / SMALL < 11


@figure("f6-04-how-much-phlogiston", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A very small grey cube with the words: the tin, 160 cubic centimetres. Beside it a cube that is more than ten times as "
            "wide and high, with grey marks in it and the words: the phlogiston that it needs, 180 litres.")
def how_much_phlogiston(c):
    page(c, FULL, 2.95)
    c.segment((0.3, 1.0), (13.1, 1.0), color=WOOD, width=1.8)
    for x, s, colour in ((2.4, SMALL, METAL), (6.3, BIG, GREY)):
        d = 0.32 * s
        c.polygon([(x, 1.02), (x + s, 1.02), (x + s, 1.02 + s), (x, 1.02 + s)], color=colour, fill=tint(colour, 0.4 if s < 1 else 0.9), width=1.1)
        c.polygon([(x, 1.02 + s), (x + s, 1.02 + s), (x + s + d, 1.02 + s + 0.6 * d), (x + d, 1.02 + s + 0.6 * d)], color=colour, fill=tint(colour, 0.7 if s < 1 else 0.95), width=1.1)
        c.polygon([(x + s, 1.02), (x + s + d, 1.02 + 0.6 * d), (x + s + d, 1.02 + s + 0.6 * d), (x + s, 1.02 + s)], color=colour, fill=tint(colour, 0.2 if s < 1 else 0.8), width=1.1)
    marks(c, [(6.3 + BIG * (i + 0.5) / 8, 1.02 + BIG * (j + 0.5) / 8) for i in range(8) for j in range(8) if not (1 < i < 6 and 1 < j < 6)])
    say(c, 6.3 + BIG / 2, 1.5 + BIG / 2, ["the phlogiston", "that it needs", r"\textbf{180 litres}"], size="normalsize", lead=0.5)
    say(c, 2.65, 2.9, ["the tin of Brun", r"\textbf{160 cm\textthreesuperior}"] if False else ["the tin of Brun", r"\textbf{160 cm$^3$}"], size="normalsize", lead=0.5)
    c.segment((2.65, 2.1), (2.65, 1.75), color=GREY, width=0.8)
    say(c, 6.7, 0.5, "both drawn to the same scale", color=GREY)
