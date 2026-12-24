"""P6, Chapter 4, fig:mon-mixing-self. A wall is taken away between two halves with the same gas, and with two gases."""

from _p6_04 import ENERGY, FULL, SMALL, WAY, arrow, card, disc, page, places, rect, words

from chb.figlib import figure


@figure("p6-04-mixing-with-itself", size=(FULL, 2.7), kind="drawing",
        alt="Two rows of vessels, before and after a wall is taken away. Upper row: full discs of argon on both sides, and "
            "the entropy grows by nothing. Lower row: argon left as full discs and neon right as open rings; after it both "
            "are everywhere, and the entropy of each mole grows by R ln 2.")
def f(c):
    page(c, FULL, 2.7)
    words(c, 2.6, 6.5, "with a wall")
    words(c, 7.6, 6.5, "without the wall")
    for row, y in enumerate((3.7, 0.7)):
        left, right = places(3, 10, 0.75, y + 0.25, 2.35, y + 2.05, 0.42), places(5, 10, 2.85, y + 0.25, 4.45, y + 2.05, 0.42)
        rect(c, 0.5, y, 4.7, y + 2.3, width=1.4)
        c.segment((2.6, y), (2.6, y + 2.3), width=2.0)
        rect(c, 5.5, y, 9.7, y + 2.3, width=1.4)
        for p in left:
            disc(c, *p)
        for p in right:
            disc(c, *p, color=ENERGY if row else WAY, light=bool(row))
        for i, p in enumerate(places(11, 20, 5.75, y + 0.25, 9.45, y + 2.05, 0.42)):
            disc(c, *p, color=ENERGY if row and i % 2 else WAY, light=bool(row and i % 2))
        arrow(c, (4.8, y + 1.15), (5.4, y + 1.15), width=1.4)
        names = ("argon", "argon") if not row else ("argon", "neon")
        words(c, 1.55, y - 0.28, names[0], size=SMALL, color=WAY)
        words(c, 3.65, y - 0.28, names[1], size=SMALL, color=ENERGY if row else WAY)
    card(c, 10.2, 4.35, 13.2, 5.35, ["nothing new"], color=WAY)
    card(c, 10.2, 1.15, 13.2, 2.55, [r"$+\,R\ln2$", "for each mole"], color=ENERGY)
