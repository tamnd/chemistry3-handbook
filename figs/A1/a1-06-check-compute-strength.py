"""A1, Chapter 6, fig:act-check-strength. Four solutions with the amounts of their ions."""

from _a1_06 import STRUT, beaker, page

from chb.figlib import FULL, figure

FOUR = (("A", ((1, 0.10, r"\mathrm{Na^+}"), (-1, 0.10, r"\mathrm{Cl^-}"))), ("B", ((2, 0.05, r"\mathrm{Ca^{2+}}"), (-1, 0.10, r"\mathrm{Cl^-}"))),
        ("C", ((2, 0.05, r"\mathrm{Mg^{2+}}"), (-2, 0.05, r"\mathrm{SO_4^{2-}}"))), ("D", ((1, 0.06, r"\mathrm{Na^+}"), (-3, 0.02, r"\mathrm{PO_4^{3-}}"))))
STRENGTH = [sum(z * z * n for z, n, _ in ions) / 2 for _, ions in FOUR]
assert [round(i, 3) for i in STRENGTH] == [0.10, 0.15, 0.20, 0.12] and all(abs(sum(z * n for z, n, _ in ions)) < 1e-9 for _, ions in FOUR)


@figure("a1-06-check-compute-strength", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four beakers of one litre. A holds 0.10 mol of sodium ions and 0.10 of chloride. B holds 0.05 mol of calcium and 0.10 of chloride. C holds 0.05 mol of magnesium and 0.05 "
            "of sulfate. D holds 0.06 mol of sodium and 0.02 of phosphate.")
def four(c):
    page(c, FULL, 1.75)
    for k, (name, ions) in enumerate(FOUR):
        x = 1.75 + 3.32 * k
        beaker(c, x, 0.3, 2.9, 3.2, 0.72)
        c.text((x, 3.95), STRUT + name)
        for j, (_z, n, word) in enumerate(ions):
            c.text((x, 1.85 - 0.72 * j), rf"{n:.2f} mol ${word}$")
