"""P2, Chapter 9, fig:buf-count-the-crowd. How much each kind of ion counts in the ionic strength of the standard of 1961."""

from _p2_09 import BASE
from _p2_09_nbs import ACID_1961, BASE_1961

from chb.figlib import FULL, figure, tint

IONS = (("\\mathrm{K^+}", ACID_1961, 1), ("\\mathrm{H_2PO_4^-}", ACID_1961, 1), ("\\mathrm{Na^+}", 2 * BASE_1961, 1),
        ("\\mathrm{HPO_4^{2-}}", BASE_1961, 2))
HALF = [m * z * z / 2 for _, m, z in IONS]
TOTAL = sum(HALF)
assert round(TOTAL, 4) == 0.1000 and abs(TOTAL - ACID_1961 - 3 * BASE_1961) < 1e-12
assert round(HALF[3] / TOTAL, 2) == 0.61 and round(IONS[3][1] / sum(m for _, m, _ in IONS), 2) == 0.28
S = 1000 * 0.058                                       # units of the drawing for 1 mol/kg


@figure("p2-09-count-the-crowd", size=(FULL, 1.75), kind="graph",
        alt="Two columns of bars for four ions in mmol for each kilogram of water. Amounts: potassium 8.7, dihydrogenphosphate 8.7, sodium 60.9, "
            "hydrogenphosphate 30.4. In the ionic strength they count 4.3, 4.3, 30.4 and 60.9, together 100.")
def count_the_crowd(c):
    for k, ((name, m, z), part) in enumerate(zip(IONS, HALF, strict=True)):
        y = 4.0 - 1.15 * k
        c.label((-0.3, y), name, pos="left", gap=0)
        col = BASE if z == 2 else "#9AA3AF"
        for x0, v in ((0.0, m), (8.4, part)):
            c.path([(x0, y - 0.35), (x0 + S * v, y - 0.35), (x0 + S * v, y + 0.35), (x0, y + 0.35)], closed=True, fill=tint(col, 0.45), color="ink",
                   width=0.7)
            c.text((x0 + S * v + 0.15, y), f"{1000 * v:.1f}", pos="right", gap=0)
        c.label((6.6, y), "\\times\\ \\frac{%d^2}{2}" % z, pos="center")
    c.text((0, 5.05), "in the glass, mmol/kg", pos="right", gap=0)
    c.text((8.4, 5.05), "in the ionic strength, together 100", pos="right", gap=0)
    c.view(-2.6, 16.2, -0.1, 5.5)
