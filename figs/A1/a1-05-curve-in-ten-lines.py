"""A1, Chapter 5, fig:abt-ten-lines. The row for pH 5 as a path in four boxes, and its point among the ten others."""

from _a1_05 import ANALYTE, ETHANOIC, FLASK, STRUT, TITRANT, dot, draw, graph, mean_charge, page, volume, way
from _a1_ideas import box, link

from chb.figlib import FULL, figure

ROWS = (3, 4, 4.757, 5, 6, 7, 8, 9, 10, 11, 12)
assert [f"{volume(p, FLASK):.2f}" for p in ROWS] == ["0.18", "3.69", "12.49", "15.90", "23.65", "24.86", "24.99", "25.00", "25.05", "25.51", "30.56"]
assert f"{mean_charge(ETHANOIC, 5):.3f}" == "0.636"


@figure("a1-05-curve-in-ten-lines", size=(FULL, 3.05), aspect="auto", kind="graph",
        alt="Four boxes in a column on the left: pH 5, then the surplus 0.00001 mol/L, then the mean charge 0.636, then the volume 15.90 mL. On the right the point for this row lies on "
            "the curve with ten other points from pH 3 to pH 12.")
def ten(c):
    page(c, FULL, 3.05)
    words = ("pH = 5", r"$\Delta = 0.00001$ mol/L", r"$\bar{z} = 0.636$", r"$V = 15.90$ mL")
    b = [box(c, 2.35, 6.35 - 1.6 * k, 4.1, 0.85, [STRUT + w], TITRANT if k in (0, 3) else ANALYTE, k == 3) for k, w in enumerate(words)]
    for k, t in enumerate(("the water", "the crowd", "one division")):
        link(c, b[k], b[k + 1], STRUT + t, side=1)
    f = graph(c, (0, 32), (0, 14), (5.85, 1.15, 13.0, 6.5), range(0, 31, 5), range(0, 15, 2))
    draw(c, f, way(lambda p: volume(p, FLASK), 0, 32), ANALYTE, 1.2)
    for p in ROWS:
        dot(c, f(volume(p, FLASK), p), TITRANT if p == 5 else ANALYTE, 0.15 if p == 5 else 0.09)
    c.arrow((4.5, 1.75), f(15.2, 4.65), color=TITRANT, width=1.1)
