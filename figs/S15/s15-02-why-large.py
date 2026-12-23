"""S15, Chapter 2, fig:doz-why-large. A grain of salt counted in ones, in dozens and in moles."""

from _s15 import MARK, STRUT, page
from _s15_02 import N_A, cube, sci

from chb.figlib import FULL, figure, tint

EDGE, DENSITY, M = 0.03, 2.17, 58.44               # cm, g/cm3, g/mol
MASS = EDGE ** 3 * DENSITY
PAIRS = MASS / M * N_A
assert round(PAIRS / 1e17, 1) == 6.0 and round(PAIRS / 12 / 1e16, 1) == 5.0 and round(PAIRS / N_A * 1e6, 2) == 1.0


@figure("s15-02-why-large", size=(FULL, 1.9), kind="drawing",
        alt="Left: a cube of salt with an edge of 0.3 mm on a dark plate. Right: three lines. Counted one by one: 6.0 times ten to the 17 pairs of ions. "
            "Counted in dozens: 5.0 times ten to the 16 dozen. Counted in moles: 0.000 001 mol, a millionth of a mole.")
def grain(c):
    page(c, FULL, 1.9)
    c.path([(0.3, 0.95), (4.0, 0.95), (4.4, 2.1), (0.7, 2.1)], closed=True, width=0.8, fill=tint("ink", 0.35))
    cube(c, 1.35, 1.35, 1.35, "#64748B", front=0.86)
    c.arrow((1.98, 0.6), (1.35, 0.6), color=MARK, width=0.8)
    c.arrow((2.07, 0.6), (2.7, 0.6), color=MARK, width=0.8)
    c.text((2.02, 0.22), "0.3 mm", pos="center", color=MARK)
    c.text((2.2, 4.3), "one grain of salt", pos="center")
    for y, how, n, of in ((3.6, "one by one", sci(PAIRS, 2), "pairs of ions"), (2.4, "in dozens", sci(PAIRS / 12, 2), "dozen"),
                          (1.2, "in moles", r"0.000\,001", "mol, a millionth")):
        good = how == "in moles"
        c.rounded_rect(5.0, y - 0.5, 13.3, y + 0.5, 0.08, color=MARK if good else "muted", width=1.4 if good else 0.7, fill=tint("#0F6868", 0.9) if good else "white")
        c.text((5.2, y), STRUT + how, pos="right", gap=0)
        c.label((9.8, y), n, pos="left", gap=0)
        c.text((10.0, y), STRUT + of, pos="right", gap=0)
