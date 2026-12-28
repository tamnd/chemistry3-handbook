"""B2, Chapter 14, what travels."""

from _b2_07 import mol
from _b2_09 import molecule
from _b2_14 import GREY, lines, page, panel, words

from chb.figlib import FULL, figure

H = 3.6


@figure("b2-14-what-travels", size=(FULL, H), kind="structure",
        alt="Six panels, one for each molecule in the blood, with its structure, the organs it comes from on the left and the organs it goes to on the right.")
def f(c):
    page(c, FULL, H)
    rows = (("glucose", "alpha-d-glucose", 0.46, ["gut", "liver"], ["all five"]),
            ("lactate", "lactate-s", 0.6, ["red cells", "muscle"], ["liver, heart", "muscle"]),
            ("alanine", "alanine-zwitterion", 0.6, ["muscle"], ["liver"]),
            ("fatty acids", None, 0.24, ["fat tissue"], ["muscle", "liver"]),
            ("glycerol", "glycerol", 0.6, ["fat tissue"], ["liver"]),
            ("ketone bodies", None, 0.6, ["liver"], ["muscle", "brain"]))
    for k, (head, name, bond, a, b) in enumerate(rows):
        x, y = 0.1 + 4.46 * (k % 3), 4.75 - 4.55 * (k // 3)
        panel(c, x, y, x + 4.34, y + 4.3, GREY, k=0.95)
        words(c, x + 2.17, y + 3.9, head)
        if name:
            mol(c, name, x + 2.17, y + 2.5, bond)
        elif head == "fatty acids":
            c.path([(x + 0.35 + 0.17 * i, y + (2.6 if i % 2 else 2.4)) for i in range(16)], color="ink", width=1.1)
            words(c, x + 0.37 + 0.17 * 15, y + 2.62, r"$\mathrm{COO^-}$", pos="right")
        else:
            molecule(c, (x + 2.95, y + 2.3), "C(=O)([O-])CC(O)C", [(0, 0), (1, 0.5), (0, -1), (-1, 0.5), (-2, 0), (-2, -1), (-3, 0.5)], 0.6)
        lines(c, x + 0.95, y + 0.75, a)
        lines(c, x + 3.42, y + 0.75, b)
        if head == "ketone bodies":
            c.arrow((x + 1.75, y + 1.0), (x + 2.55, y + 1.0), color="#B91C1C", width=0.8)
            c.arrow((x + 1.75, y + 0.5), (x + 2.55, y + 0.5), color="#B91C1C", width=4.0)
        else:
            c.arrow((x + 1.75, y + 0.75), (x + 2.55, y + 0.75), color="#B91C1C", width=2.0)
