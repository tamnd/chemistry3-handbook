"""P1, Chapter 2, fig:mol-three-views-mole. Five grams of salt in three views."""

from _p1_02 import MOLE, NA

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

MASS = 5.00
AMOUNT = MASS / MOLE["salt"]
assert f"{AMOUNT:.4f}" == "0.0856" and f"{AMOUNT * NA / 1e22:.2f}" == "5.15"


@figure("p1-02-three-views-mole", size=(FULL, 2.05), panels=3, kind="three-views",
        alt="Three pictures of 5.00 g of salt. A heap of salt on a scale that shows 5.00 g. A block of sodium ions and "
            "chloride ions that alternate, 5.15 times ten to the 22 pairs in the heap. The formula NaCl, solid, with "
            "the mass 5.00 g, the mass of one mole 58.44 g, and the amount 0.0856 mol.")
def three_views_mole(see, do, symbols):
    ch.three_views(see, do, symbols)
    c = see
    c.path([(1.2, 0.9), (8.8, 0.9), (9.2, 3.1), (0.8, 3.1)], closed=True, fill=tint("ink", 0.86), width=0.8)
    c.rounded_rect(0.6, 3.1, 9.4, 3.5, 0.15, width=0.8, fill=tint("ink", 0.7))
    c.rounded_rect(3.0, 1.2, 7.0, 2.8, 0.15, width=0.5, fill="white")
    c.text((5, 2.0), "5.00 g")
    c.path([(2.3, 3.5), (3.4, 4.35), (4.4, 5.05), (5.0, 5.3), (5.7, 5.0), (6.6, 4.4), (7.7, 3.5)], closed=True,
           fill="white", width=0.8)
    for x, y in ((3.4, 3.8), (4.2, 4.3), (4.9, 4.8), (5.0, 3.9), (5.8, 4.4), (6.3, 3.8), (4.3, 3.7), (6.9, 3.7)):
        c.polygon([(x - 0.12, y - 0.12), (x + 0.12, y - 0.12), (x + 0.12, y + 0.12), (x - 0.12, y + 0.12)],
                  fill=tint("ink", 0.9), color="muted", width=0.4)
    c.text((5, 6.7), "a teaspoon of salt")
    c = do
    for i in range(4):
        for j in range(3):
            symbol, r = (("Na", 0.55) if (i + j) % 2 else ("Cl", 0.88))
            ch.atom(c, (2.75 + 1.5 * i, 1.6 + 1.5 * j), symbol, r=r, show="mark")
    c.label((5, 7.4), "5.15\\times 10^{22}", pos="center")
    c.text((5, 6.35), "pairs of ions")
    c = symbols
    c.label((5, 7.5), ch.tex("NaCl", "s"), pos="center")
    c.label((5, 5.3), "n = \\frac{5.00\\,\\mathrm{g}}{58.44\\,\\mathrm{g/mol}}", pos="center")
    c.label((5, 2.6), "n = 0.0856\\,\\mathrm{mol}", pos="center")
