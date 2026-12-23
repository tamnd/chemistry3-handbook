"""P3, Chapter 12, fig:ext-lab-water-gas-rows. One row of the lab as a chain of four steps."""

import math

from _p3_12 import GIBBS, OLD, constant, formed, page, rt, shift, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
G = shift(600)
K = constant(G, 600)
assert (round(formed("CO2", 600), 3), round(formed("CO", 600), 3), round(formed("H2O", 600), 3), round(G, 3)) == (-395.182, -164.486, -214.007, -16.689)
assert round(-G / rt(600), 3) == 3.345 and round(K, 1) == 28.4 and OLD[600] == 27.08 and round(K / OLD[600], 3) == 1.048
assert math.isclose(math.exp(3.345), 28.36, rel_tol=1e-3)
STEPS = (("take the row", "$-395.182 + 164.486 + 214.007$", "$\\mathrm{CO_2}$ minus $\\mathrm{CO}$ minus $\\mathrm{H_2O}$"),
         ("$\\Delta G^\\circ$", "$-16.689$ kJ/mol", "divide by $-RT = -4.989$ kJ/mol"), ("$\\ln K$", "$3.345$", "key $\\mathrm{e}^x$"),
         ("$K$", "$28.4$", "divide by $27.08$ of 1945"), ("the ratio", "$1.048$", ""))


@figure("p3-12-lab-water-gas-rows", size=(FULL, 2.7), kind="drawing",
        alt="Five boxes under each other for 600 K. The three table values give a standard Gibbs energy of minus 16.689 kJ/mol. Divided by minus RT it is 3.345, "
            "the logarithm of K. K is 28.4. Divided by the 27.08 of 1945 it gives a ratio of 1.048.")
def one_row(c):
    page(c, FULL, 2.7)
    for k, (name, value, do) in enumerate(STEPS):
        y = 6.25 - 1.36 * k
        c.rounded_rect(3.0, y - 0.38, 8.3, y + 0.38, 0.1, color=GIBBS, width=0.9, fill=tint(GIBBS, 0.93 if k < 4 else 0.8))
        c.text((5.65, y), value)
        words(c, (2.8, y), name, pos="left", gap=0) if not name.startswith("$") else c.text((2.8, y), name, pos="left", gap=0)
        if k < 4:
            c.arrow((5.65, y - 0.42), (5.65, y - 0.94), color=GIBBS, width=1.1)
            words(c, (5.95, y - 0.68), do, pos="right", color="mutedtext", gap=0) if k else c.text((8.5, y), do, pos="right", color="mutedtext", gap=0)
