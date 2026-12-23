"""O1, Chapter 3, fig:whe-two-values. The two ways to count water, with one reaction."""

import math

from _o1_03 import page, table, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure

LITRE = 997.05 / 18.0153
SHIFT = math.log10(LITRE)
HYDROXIDE = PKA["water"][0] - PKA["ethyne"][0]
assert round(LITRE, 1) == 55.3 and round(14 + SHIFT, 2) == 15.74 and round(HYDROXIDE + SHIFT, 1) == -9.3


@figure("o1-03-two-values-for-water", size=(FULL, 1.75), kind="drawing",
        alt="A table with two rows. Water left out, as in this book: H3O+ 0, ethanoic acid 4.76, water 14.00, ethanol 15.9, and K for hydroxide with ethyne ten to the "
            "power of -11. Water counted with 55.3 mol in each litre: H3O+ -1.74, ethanoic acid 4.76, water 15.74, ethanol 15.9, and K ten to the power of -9.3.")
def two_values(c):
    page(c, FULL, 1.75)
    rows = [["", r"$\mathrm{H_3O^+}$", r"$\mathrm{CH_3COOH}$", r"$\mathrm{H_2O}$", r"$\mathrm{C_2H_5OH}$", r"$\mathrm{OH^-}$ and ethyne"],
            ["water left out", "$0$", "$4.76$", "$14.00$", "$15.9$", r"$K = 10^{-11}$"],
            ["water as 55.3 mol/L", r"$-1.74$", "$4.76$", "$15.74$", "$15.9$", r"$K = 10^{-9.3}$"]]
    colours = {(i, j): "accent" for i in (1, 2) for j in (1, 3)}
    table(c, 0.2, 4.1, [3.5, 1.6, 1.9, 1.6, 1.7, 2.6], rows, leading=0.95, colours=colours)
    words(c, 0.28, 0.55, "The book in your hand uses the first row.", "mutedtext", "right")
