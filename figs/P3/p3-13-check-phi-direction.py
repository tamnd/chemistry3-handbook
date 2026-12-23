"""P3, Chapter 13, fig:sqz-check-phi-direction. Three invented gases and their fugacity coefficients."""

from _p3_13 import GOLD, LEAF, SKY, grid, page

from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("p3-13-check-phi-direction", size=(WIDE, 1.7), kind="drawing",
        alt="A table for the reaction A plus B gives C at some pressure. The coefficient of A is 1.10, that of B 1.05 and "
            "that of C 0.80.")
def check_phi_direction(c):
    page(c, WIDE, 1.7)
    c.text((5.4, 3.75), "$\\mathrm{A + B \\rightleftharpoons C}$")
    grid(c, 1.4, 3.2, (2.0, 2.0, 2.0, 2.0), [("$\\phi$", "1.10", "1.05", "0.80")], ("gas", "A", "B", "C"), row=0.95, colours={1: SKY, 2: GOLD, 3: LEAF})
