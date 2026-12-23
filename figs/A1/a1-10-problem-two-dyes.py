"""A1, Chapter 10, fig:bee-problem-two-dyes. The coefficients of two metals at two wavelengths, and the readings of the mixture."""

from _a1_10 import ANALYTE, PRODUCT, STRUT, W, WRONG, page, tint

from chb.figlib import FULL, figure

COEFF = ((400, 15.2, 5.60, 0.336), (505, 0.533, 5.07, 0.187))
Y0, YA, UNIT, TALL = 3.15, 0.6, 0.2, 4.6


@figure("a1-10-problem-two-dyes", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Two groups of bars. At 400 nm the coefficient of chromium is 15.2 and of cobalt 5.60, and the mixture reads 0.336. At 505 nm they are 0.533 and 5.07, and the mixture "
            "reads 0.187.")
def two(c):
    page(c, FULL, 2.95)
    c.text((0.1, Y0 + 1.6), STRUT + "one metal,", pos="right", color="mutedtext")
    c.text((0.1, Y0 + 1.15), STRUT + "L/(mol cm)", pos="right", color="mutedtext")
    c.text((0.1, YA + 0.95), STRUT + "mixture,", pos="right", color="mutedtext")
    c.text((0.1, YA + 0.5), STRUT + "absorbance", pos="right", color="mutedtext")
    for k, (nm, cr, co, a) in enumerate(COEFF):
        x = 5.0 + 5.4 * k
        for dx, v, name, colour in ((-0.85, cr, r"$\mathrm{Cr^{3+}}$", PRODUCT), (0.85, co, r"$\mathrm{Co^{2+}}$", WRONG)):
            h = UNIT * v
            c.polygon([(x + dx - 0.6, Y0), (x + dx + 0.6, Y0), (x + dx + 0.6, Y0 + h), (x + dx - 0.6, Y0 + h)], fill=tint(colour, 0.45), color=colour, width=1.0)
            c.text((x + dx, Y0 + h + 0.3), STRUT + f"{v:g}" + ("0" if v == 5.6 else ""), color=colour)
            c.text((x + dx, Y0 - 0.32), STRUT + name, color=colour)
        c.segment((x - 1.9, Y0), (x + 1.9, Y0), color="ink", width=1.0)
        c.text((x, 7.0), STRUT + f"{nm} nm")
        c.polygon([(x - 0.6, YA), (x + 0.6, YA), (x + 0.6, YA + TALL * a), (x - 0.6, YA + TALL * a)], fill=tint(ANALYTE, 0.45), color=ANALYTE, width=1.0)
        c.segment((x - 1.9, YA), (x + 1.9, YA), color="ink", width=1.0)
        c.text((x + 0.8, YA + TALL * a / 2), STRUT + f"{a:g}", pos="right", color=ANALYTE)
