"""A1, Chapter 3, fig:std-washing-soda-crystal. The formula unit of washing soda counted out, and the masses as a bar."""

from _a1_03 import STRUT, page, tint

from chb.figlib import FULL, figure, particles

SODA, WATER = 105.99, 10 * 18.015
PART = 100 * SODA / (SODA + WATER)
assert round(PART, 2) == 37.04


@figure("a1-03-washing-soda-crystal", size=(FULL, 1.95), aspect="auto", kind="particles",
        alt="Left two sodium ions and a carbonate ion, right ten water molecules in two rows of five. Below, a bar: 37.04 percent of the mass is sodium carbonate and 62.96 "
            "percent is water.")
def soda(c):
    page(c, FULL, 1.95)
    for y in (4.3, 3.1):
        particles.molecule(c, (0.85, y), "Na+", r=0.34, show="symbol")
    particles.molecule(c, (2.95, 3.7), "CO3^2-", r=0.32)
    c.text((4.75, 3.7), STRUT + "and")
    for j in range(2):
        for i in range(5):
            particles.molecule(c, (6.1 + 1.6 * i, 4.3 - 1.2 * j), "H2O", r=0.27)
    x0, x1 = 0.2, 13.26
    m = x0 + (x1 - x0) * PART / 100
    c.polygon([(x0, 0.95), (m, 0.95), (m, 1.75), (x0, 1.75)], fill=tint("#6B7280", 0.7), color="ink", width=0.9)
    c.polygon([(m, 0.95), (x1, 0.95), (x1, 1.75), (m, 1.75)], fill="#CFE5F0", color="ink", width=0.9)
    c.text(((x0 + m) / 2, 1.35), STRUT + "37.04 \\%")
    c.text(((m + x1) / 2, 1.35), STRUT + "62.96 \\%")
    c.text(((x0 + m) / 2, 0.45), STRUT + "sodium carbonate", color="mutedtext")
    c.text(((m + x1) / 2, 0.45), STRUT + "water", color="mutedtext")
