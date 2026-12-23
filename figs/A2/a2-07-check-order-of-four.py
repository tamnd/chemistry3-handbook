"""A2, Chapter 7, fig:shi-check-four. Four molecules, one CH3 of each in colour."""

from _a2_07 import FULL, STRUT, draw, figure, page, tag

FOUR = (("butane", "A", 1), ("toluene", "B", 1), ("chloromethane", "C", 1), ("methyl-propanoate", "D", 6))


@figure("a2-07-check-order-of-four", size=(FULL, 1.55), aspect="auto", kind="structure",
        alt="Four formulas with the letters A to D. A is butane with one CH3 at its end in colour. B is toluene with its CH3 in colour. "
            "C is chloromethane with its CH3 in colour. D is methyl propanoate with the CH3 on the oxygen atom in colour.")
def four(c):
    page(c, FULL, 1.55)
    for k, (name, letter, n) in enumerate(FOUR):
        x = 1.7 + 3.3 * k
        tag(c, x, 3.6, letter, colour="ink")
        draw(c, name, x, 1.8, 0.75, letters=(n,), highlight=(n,))
        c.text((x, 0.25), STRUT + name.replace("-", " "), color="mutedtext")
