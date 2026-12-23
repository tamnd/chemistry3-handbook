"""P4, Chapter 12, fig:cro-check-charges. Three pairs of ions of the same size: products -2, +4 and +1."""

from _p4_12 import FULL, card, ion, page

from chb.figlib import figure

PAIRS = (("A", "+", "2-"), ("B", "2+", "2+"), ("C", "+", "+"))


@figure("p4-12-check-charges", size=(FULL, 1.25), kind="drawing",
        alt="Three cards with two ions of the same size each. In A one plus charge and two minus charges, in B two plus charges and two plus charges, in C one "
            "plus charge and one plus charge.")
def pairs(c):
    page(c, FULL, 1.25)
    for i, (name, a, b) in enumerate(PAIRS):
        x = 2.3 + 4.43 * i
        card(c, x - 2.0, 0.3, x + 2.0, 2.85)
        c.text((x - 1.65, 2.4), name, size="large")
        ion(c, x - 0.62, 1.4, a, 0.5)
        ion(c, x + 0.82, 1.4, b, 0.5)
