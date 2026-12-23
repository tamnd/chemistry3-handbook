"""A1, Chapter 9, fig:grv-path. From the mass of the solid to the mass of the ion, in three steps and in one."""

from _a1_09 import ANALYTE, PRODUCT, STRUT, W, box, go, lines, page, tint

from chb.figlib import FULL, figure

H = 2.65
M = {"SO4": 96.06, "BaSO4": 233.38, "Fe": 55.845, "Fe2O3": 159.69}
F, F2 = M["SO4"] / M["BaSO4"], 2 * M["Fe"] / M["Fe2O3"]
assert (round(F, 4), round(F2, 4)) == (0.4116, 0.6994)


@figure("a1-09-path-of-the-factor", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four boxes in a row: mass of the solid, amount of the solid, amount of the ion, mass of the ion. Between them stand: divide by the molar mass of the solid; count the ions in one "
            "unit; multiply by the molar mass of the ion. One long arrow goes from the first to the last box with the words: times F, in one step. Below is iron in iron(III) oxide: one "
            "unit holds two iron atoms, and the factor is 0.6994.")
def path(c):
    page(c, FULL, H)
    w, xs = 2.35, [1.28 + 3.63 * i for i in range(4)]
    rows = (("mass", "of the solid"), ("amount", "of the solid"), ("amount", "of the ion"), ("mass", "of the ion"))
    for i, (x, r) in enumerate(zip(xs, rows, strict=True)):
        colour = PRODUCT if i < 2 else ANALYTE
        box(c, x - w / 2, 3.2, x + w / 2, 4.3, fill=tint(colour, 0.88), color=colour, width=1.2)
        lines(c, x, 3.75, r)
    for i, t in enumerate(("$\\div\\,M(\\text{solid})$", "$\\times\\,n$", "$\\times\\,M(\\text{ion})$")):
        go(c, (xs[i] + w / 2 + 0.06, 3.75), (xs[i + 1] - w / 2 - 0.06, 3.75))
        c.text(((xs[i] + xs[i + 1]) / 2, 2.75), STRUT + t)
    c.path([(xs[0], 4.35), (xs[0], 5.3), (xs[3], 5.3), (xs[3], 4.4)], color=PRODUCT, width=1.8, arrow="->")
    c.text((W / 2, 5.75), STRUT + "in one step: times the factor $F$", color=PRODUCT)
    c.segment((0.1, 2.2), (W - 0.1, 2.2), color="light", width=0.8)
    lines(c, 0.15, 1.55, ("sulfate in $\\mathrm{BaSO_4}$", "iron in $\\mathrm{Fe_2O_3}$"), pos="right", step=0.8)
    lines(c, 4.1, 1.55, ("one ion in one unit, $n = 1$", "two atoms in one unit, $n = 2$"), pos="right", step=0.8)
    lines(c, 9.15, 1.55, (f"$F = 96.06/233.38 = {F:.4f}$", f"$F = 2 \\times 55.85/159.69 = {F2:.4f}$"), pos="right", step=0.8)
