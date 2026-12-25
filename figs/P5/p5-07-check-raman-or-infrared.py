"""P5, Chapter 7, fig:ram-check-which. Five dances with letters and without an answer."""

from _p5 import GREY, SHAKE, STRUT, atom, page
from _p5_07 import AGAINST, BEND, IN_STEP, dioxide

from chb.figlib import figure


def two(c, x, y, left, right):
    c.segment((x - 0.55, y), (x + 0.55, y), color=GREY, width=2.2)
    for s, name in ((-1, left), (1, right)):
        r = 0.2 if name == "H" else 0.28
        atom(c, x + 0.55 * s, y, name)
        c.arrow((x + s * (0.55 + r + 0.05), y), (x + s * (1.15 + r), y), color=SHAKE, width=1.5)


@figure("p5-07-check-raman-or-infrared", size=(5.3, 1.95), kind="drawing",
        alt="Five molecules with arrows. A: nitrogen, both atoms go outward. B: hydrogen chloride, both atoms go outward. C: carbon dioxide, the carbon goes up and the ends go down. D: carbon dioxide, both ends go outward. E: carbon dioxide, the carbon goes right and both ends go left.")
def which(c):
    page(c, 5.3, 1.95)
    for letter, x, y in (("A", 0.6, 3.9), ("B", 7.2, 3.9), ("C", 0.4, 1.5), ("D", 4.75, 1.5), ("E", 9.2, 1.5)):
        c.text((x, y), STRUT + r"\textbf{" + letter + "}")
    two(c, 3.0, 3.9, "N", "N")
    two(c, 9.6, 3.9, "H", "Cl")
    dioxide(c, 2.25, 1.5, across=BEND, size=1.0)
    dioxide(c, 6.7, 1.5, IN_STEP, size=1.0)
    dioxide(c, 11.3, 1.5, AGAINST, size=1.0)
