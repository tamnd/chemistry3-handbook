"""P7, Chapter 9, fig:way-three-boxes-one-rule. Half of each neighbour jumps into the box in the middle."""

from _p7 import STRUT, page
from _p7_09 import PARTNER, cells

from chb.figlib import FULL, figure

LEFT, RIGHT = 0.8, 0.4
MEAN = (LEFT + RIGHT) / 2
assert round(MEAN, 9) == 0.6


@figure("p7-09-three-boxes-one-rule", size=(FULL, 2.3), kind="drawing",
        alt="Two rows of three boxes. Above, before the step: 0.8 at the left, 0.4 at the right, and in the middle box the words: all jump out. Two arrows with the word half lead from the "
            "outer boxes down to the middle box of the lower row. There stands 0.6, after the step.")
def rule(c):
    page(c, FULL, 2.3)
    x, w, h = 4.3, 2.4, 1.0
    cells(c, x, 4.1, w, h, (LEFT, "white", RIGHT), ("0.8", "all jump out", "0.4"))
    cells(c, x, 1.0, w, h, ("white", MEAN, "white"), ("", "0.6", ""))
    for a, b, side in ((x + 0.7 * w, x + 1.3 * w, "left"), (x + 2.3 * w, x + 1.7 * w, "right")):
        c.arrow((a, 4.0), (b, 2.1), color=PARTNER, width=1.6)
        c.text(((a + b) / 2 + (-0.35 if side == "left" else 0.35), 3.05), STRUT + "half", pos=side, gap=0)
    c.text((x - 0.3, 4.6), STRUT + "before the step", pos="left", gap=0)
    c.text((x - 0.3, 1.5), STRUT + "after the step", pos="left", gap=0)
    c.text((x + 0.5 * w, 5.35), STRUT + "left neighbour", color="mutedtext")
    c.text((x + 2.5 * w, 5.35), STRUT + "right neighbour", color="mutedtext")
    c.text((x + 1.5 * w, 0.5), r"$\frac12\,(0.8 + 0.4)$")
