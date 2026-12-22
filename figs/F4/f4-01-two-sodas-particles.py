"""F4, Chapter 1, fig:nam-ions. Nearly equal masses of the two sodas as ions: 10 formula units of sodium hydrogencarbonate
(840.06 g/mol together) and 8 of sodium carbonate (847.90 g/mol together)."""

from _f4_names import BAKING, WASHING, carbonate, page

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"
UNITS = (10, 8)
assert abs(UNITS[0] * BAKING / (UNITS[1] * WASHING) - 1) < 0.01


@figure("f4-01-two-sodas-particles", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Two boxes with ions, for the same mass of powder. Baking soda: 10 sodium ions and 10 hydrogencarbonate ions. Washing "
            "soda: 16 sodium ions and 8 carbonate ions.")
def two_sodas_particles(c):
    page(c, FULL, 2.55)
    for x0, sodium, other, hydrogen, words in ((0.15, 10, 10, True, "10 Na$^+$ and 10 HCO$_3^-$"), (6.95, 16, 8, False, "16 Na$^+$ and 8 CO$_3^{2-}$")):
        c.polygon([(x0, 1.0), (x0 + 6.35, 1.0), (x0 + 6.35, 5.75), (x0, 5.75)], fill="white", color="muted", width=0.8)
        rows, cols = 4, 5 if hydrogen else 6
        n = [0, 0]
        for j in range(rows):
            for i in range(cols):
                x, y = x0 + 0.12 + 6.05 * (i + 0.5) / cols, 1.64 + 1.16 * j
                if (i + j) % 2 if hydrogen else (i + j) % 3:
                    el.atom(c, (x, y), "Na", r=0.36, charge=1, size="scriptsize")
                    n[0] += 1
                else:
                    carbonate(c, x, y + 0.05, r=0.22, hydrogen=hydrogen)
                    n[1] += 1
        assert n == [sodium, other]
        c.text((x0 + 3.17, 0.6), r"\strut " + ("baking soda" if hydrogen else "washing soda") + ": " + words)
