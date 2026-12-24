"""S15, Chapter 9, fig:mlr-salt-brings-ions. Three units of calcium chloride as a solid, and their ions in water."""

from _s15 import MARK, WATER, page
from _s15_09 import words

from chb.figlib import FULL, elements, figure, tint

FREE = [("Ca", 8.2, 4.4), ("Ca", 10.6, 2.2), ("Ca", 12.1, 4.6), ("Cl", 9.45, 4.75), ("Cl", 8.0, 2.75), ("Cl", 9.35, 3.35), ("Cl", 10.85, 3.9), ("Cl", 12.25, 3.05), ("Cl", 9.1, 1.95)]
assert sum(s == "Cl" for s, _, _ in FREE) == 2 * sum(s == "Ca" for s, _, _ in FREE) == 6


@figure("s15-09-salt-brings-ions", size=(FULL, 2.3), kind="particles",
        alt="Left: three units of the solid, each one calcium ion between two chloride ions. An arrow with the word water. "
            "Right: three calcium ions and six chloride ions, all apart from each other in water.")
def f(c):
    page(c, FULL, 2.3)
    for k in range(3):
        y = 4.55 - 1.2 * k
        for s, dx, q, r in (("Cl", -1.15, -1, 0.55), ("Ca", 0.0, 2, 0.6), ("Cl", 1.15, -1, 0.55)):
            elements.atom(c, (2.5 + dx, y), s, r=r, charge=q)
    c.arrow((4.95, 3.35), (6.55, 3.35), color=MARK, width=1.3)
    words(c, 5.7, 3.75, "water", color=MARK)
    c.rounded_rect(7.15, 1.2, 13.1, 5.5, 0.1, width=0.9, fill=tint(WATER, 0.86))
    for s, x, y in FREE:
        elements.atom(c, (x, y), s, r=0.6 if s == "Ca" else 0.55, charge=2 if s == "Ca" else -1)
    c.label((2.5, 0.6), r"3\ \mathrm{CaCl_2(s)}", pos="center")
    c.label((10.1, 0.6), r"3\ \mathrm{Ca^{2+}(aq)}\ \text{and}\ 6\ \mathrm{Cl^-(aq)}", pos="center")
