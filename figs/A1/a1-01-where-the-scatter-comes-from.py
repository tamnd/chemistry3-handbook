"""A1, Chapter 1, fig:qst-shares. The three squares of the scatter for a lot of maize at the limit (Johansson and others, 2000)."""

from _a1 import ANALYTE, STRUT, TITRANT, page, tint

from chb.figlib import FULL, figure

PARTS = (("which kernels", 214.0, ANALYTE), ("which 50 g of the meal", 56.3, "#0F6868"), ("the analysis", 4.6, TITRANT))
TOTAL = sum(v for _, v, _ in PARTS)
assert abs(TOTAL - 274.9) < 1e-9 and [round(1000 * v / TOTAL) / 10 for _, v, _ in PARTS] == [77.8, 20.5, 1.7]


@figure("a1-01-where-the-scatter-comes-from", size=(FULL, 1.35), aspect="auto", kind="graph",
        alt="One long bar in three pieces. The choice of the kernels makes 214.0, which is 78 percent. The choice of the 50 grams of meal makes 56.3, which "
            "is 20 percent. The analysis makes 4.6, a thin piece at the end, less than 2 percent.")
def shares(c):
    page(c, FULL, 1.35)
    x, k = 0.15, 13.1 / TOTAL
    for name, v, colour in PARTS:
        w = k * v
        c.polygon([(x, 1.0), (x + w, 1.0), (x + w, 2.1), (x, 2.1)], fill=tint(colour, 0.55), color=colour, width=0.9)
        if v > 10:
            c.text((x + w / 2, 1.55), STRUT + f"{v}")
            c.text((x + w / 2, 0.6), STRUT + name, color=colour)
            c.text((x + w / 2, 2.45), STRUT + f"{100 * v / TOTAL:.0f} \\%", color="mutedtext")
        else:
            c.text((13.3, 3.05), STRUT + f"{name}: {v}, less than 2 \\%", pos="left", color=colour)
            c.segment((x + w / 2, 2.15), (x + w / 2, 2.85), color=colour, width=0.8)
        x += w
