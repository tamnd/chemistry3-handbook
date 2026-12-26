"""O3, Chapter 11, fig:ipr-check-faster-or-slower. Four steps with an empty column."""

from _o3_11 import GREY, STRUT, ion, page, words
from chb.figlib import FULL, figure


@figure("o3-11-check-faster-or-slower-in-water", size=(FULL, 2.75), kind="drawing",
        alt="Four rows with a number, a step and an empty box. One: a chloride R Cl opens into two ions. Two: an anion attacks a neutral molecule R X. Three: a cation and an anion close a bond. Four: two neutral molecules become a salt.")
def views(c):
    page(c, FULL, 2.75)
    c.text((2.3, 6.55), STRUT + "the step", color="mutedtext")
    c.text((11.3, 6.55), STRUT + "more water", color="mutedtext")
    rows = (((("RCl", 0),), "a chloride opens"), ((("HO^{-}", -1), ("RX", 0)), "an anion attacks a neutral molecule"),
            ((("R^{+}", 1), ("Cl^{-}", -1)), "a cation and an anion close a bond"), ((("R_3N", 0), ("RX", 0)), "two neutral molecules become a salt"))
    for k, (parts, t) in enumerate(rows):
        y = 5.55 - 1.45 * k
        c.text((0.5, y), rf"\textbf{{{k + 1}}}")
        for i, (name, sign) in enumerate(parts):
            ion(c, 1.75 + 1.15 * i, y, name, sign, 0.45)
        words(c, 3.8, y, t)
        c.rounded_rect(9.6, y - 0.45, 13.1, y + 0.45, 0.1, color=GREY, width=0.9)
