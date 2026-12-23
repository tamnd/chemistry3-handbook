"""S14, Chapter 5, fig:une-who-made-the-numbers. The prices of three bonds, the middle of two of them, and the surplus."""

from _s14_05 import ARROW, CHI, MARK, lean, page, words
from chb.figlib import FULL, figure, tint

HH, CLCL, HCL = 2 * 217.998 / 96.485, 2 * 121.301 / 96.485, (217.998 + 121.301 + 92.31) / 96.485
MIDDLE = (HH + CLCL) / 2
assert [f"{v:.2f}" for v in (HH, CLCL, HCL)] == ["4.52", "2.51", "4.47"] and abs(MIDDLE - 3.52) < 0.006
assert abs((HCL - MIDDLE) ** 0.5 - lean("H", "Cl")) < 0.03 and CHI["Cl"] > CHI["H"]


@figure("s14-05-who-made-the-numbers", size=(FULL, 2.6), kind="graph",
        alt="Four bars for prices in electron volts. H-H 4.52 and Cl-Cl 2.51. A dashed line at 3.52 is the middle of the two. The bar of H-Cl reaches "
            "4.47, and its part above the dashed line is the surplus, 0.95.")
def made(c):
    page(c, FULL, 2.6)
    k, y0 = 1.02, 0.95
    c.segment((0.7, y0), (9.0, y0), color="ink", width=1.0)
    for x, v, t in ((1.6, HH, "H-H"), (3.4, CLCL, "Cl-Cl"), (7.7, HCL, "H-Cl")):
        top = y0 + k * v
        c.path([(x - 0.55, y0), (x + 0.55, y0), (x + 0.55, top), (x - 0.55, top)], closed=True, fill=tint(MARK, 0.72), color=MARK, width=0.8)
        words(c, (x, 0.5), t)
        c.label((x, top), f"{v:.2f}\\,\\mathrm{{eV}}", pos="above", size="footnotesize")
    m, top = y0 + k * MIDDLE, y0 + k * HCL
    c.path([(7.15, m), (8.25, m), (8.25, top), (7.15, top)], closed=True, fill=tint(ARROW, 0.6), color=ARROW, width=0.8)
    c.segment((1.0, m), (8.5, m), color=ARROW, width=1.0, dash="dashed")
    words(c, (5.55, m + 0.3), "the middle: 3.52 eV", size="footnotesize", colour=ARROW)
    c.segment((8.35, (m + top) / 2), (8.95, (m + top) / 2), color=ARROW, width=0.8)
    words(c, (9.05, (m + top) / 2 + 0.2), "the surplus: 0.95 eV", size="footnotesize", colour=ARROW, pos="right")
    words(c, (9.05, (m + top) / 2 - 0.25), "more surplus,", size="footnotesize", pos="right")
    words(c, (9.05, (m + top) / 2 - 0.7), "more unequal atoms", size="footnotesize", pos="right")
