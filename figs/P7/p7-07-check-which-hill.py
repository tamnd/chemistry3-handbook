"""P7, Chapter 7, fig:btv-check-which-hill. Four hills after a change, one of them right."""

from _p7 import STRUT, page
from _p7_07 import draw_hill, heights

from chb.figlib import FULL, figure

SIDE = 19.3
HILLS = {"A": (-SIDE, 50 - SIDE / 2, 0.0), "B": (SIDE, 50 + SIDE / 2, 0.0), "C": (-SIDE, 50.0, 0.0), "D": (0.0, 50 - SIDE / 2, -SIDE)}
assert all(abs(a - b) < 0.01 for a, b in zip(heights(0.2), HILLS["A"], strict=True))


@figure("p7-07-check-which-hill", size=(FULL, 3.2), kind="graph",
        alt="Four panels, each with the dashed hill at rest and a solid hill. A: the left end is lower, the top is lower by half of it, the right end is "
            "the same. B: the left end is higher, the top is higher by half of it. C: the left end is lower and the top has not moved. D: the "
            "left end is the same, the top is lower and the right end is lower.")
def which(c):
    page(c, FULL, 3.2)
    for k, (name, three) in enumerate(HILLS.items()):
        x0, y0 = 1.3 + 6.4 * (k % 2), 4.95 - 3.95 * (k // 2)

        def put(x, e, x0=x0, y0=y0):
            return x0 + 4.6 * x, y0 + 0.04 * e
        draw_hill(c, put, color="muted", width=0.9, dash="dashed", ends=False)
        draw_hill(c, put, three=three)
        c.text((x0 - 0.45, y0 + 2.2), STRUT + r"\textbf{" + name + "}", pos="center")
