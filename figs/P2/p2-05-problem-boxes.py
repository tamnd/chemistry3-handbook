"""P2, Chapter 5, fig:far-problem-boxes. Hydrogen, iodine and hydrogen iodide in three boxes; (a) is at equilibrium."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BOXES = {"a": (2, 2, 6), "b": (4, 1, 6), "c": (3, 3, 4)}
QUOTIENTS = {k: hi * hi / (h * i) for k, (h, i, hi) in BOXES.items()}
assert QUOTIENTS["a"] == QUOTIENTS["b"] == 9 and round(QUOTIENTS["c"], 1) == 1.8
assert tuple(a + b for a, b in zip(BOXES["c"], (-1, -1, 2), strict=True)) == BOXES["a"]


@figure("p2-05-problem-boxes", size=(FULL, 2.2), panels=3, kind="particles",
        alt="Three boxes with molecules of H2, I2 and HI. Box (a) has 2 H2, 2 I2 and 6 HI. Box (b) has 4 H2, 1 I2 and 6 HI. Box (c) "
            "has 3 H2, 3 I2 and 4 HI.")
def problem_boxes(*panels):
    for k, (c, (h, i, hi)) in enumerate(zip(panels, BOXES.values(), strict=True)):
        c.view(-0.2, 10.2, -0.2, 10.2)
        ch.fill(c, ch.Vessel((0.3, 0.3, 9.7, 9.7)), {"H2": h, "I2": i, "HI": hi}, r=0.62, seed=21 + k, gap=0.35)
        c.path([(0, 0), (10, 0), (10, 10), (0, 10)], closed=True, color="ink", width=0.9)
        c.caption = ""
