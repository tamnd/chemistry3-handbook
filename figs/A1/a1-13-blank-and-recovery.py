"""A1, Chapter 13, fig:ubg-blank-recovery. The blank and the recovery on one scale."""

from _a1_13 import IODINE, PRODUCT, STRUT, W, graph, page
from chb.figlib import FULL, figure

H = 2.5
PER_ML = 0.04994 * 2.5 * 176.12
WITH, WITHOUT, BACK = 496.0, 496.0 + 0.06 * PER_ML, (22.42 - 0.06) * PER_ML
assert (f"{WITHOUT:.1f}", f"{BACK:.1f}", f"{BACK / 495.0 * 100:.1f}") == ("497.3", "491.7", "99.3")


@figure("a1-13-blank-and-recovery", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four levels in milligrams on one scale. Left: 497.3 without the blank and 496.0 with it, 1.3 lower. Right: 495.0 of pure vitamin C went in and 491.7 came back, 3.3 lower.")
def levels(c):
    page(c, FULL, H)
    f = graph(c, (0, 12), (490, 499), (1.3, 1.0, W - 0.2, 5.5), "", "mg", [], range(490, 500, 2))
    for x, v, name, colour in ((0.7, WITHOUT, "blank forgotten", IODINE), (3.4, WITH, "blank taken off", IODINE), (6.8, 495.0, "went in", PRODUCT), (9.5, BACK, "came back", PRODUCT)):
        c.segment(f(x, v), f(x + 1.7, v), color=colour, width=3.2)
        c.text(f(x + 0.85, v), STRUT + f"{v:.1f}", pos="above", gap=4)
        c.text((f(x + 0.85, 490)[0], 0.55), STRUT + name)
    for x, a, b in ((2.9, WITHOUT, WITH), (9.0, 495.0, BACK)):
        c.arrow(f(x, a), f(x, b), width=1.3)
        c.text(f(x + 0.1, (a + b) / 2), STRUT + f"{a - b:.1f}", pos="right")
        c.segment(f(x - 0.5, a), f(x + 0.2, a), color="muted", width=0.6, dash="dashed")
    c.segment(f(6, 490), f(6, 499), color="light", width=0.9)
