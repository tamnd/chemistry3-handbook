"""F3, Chapter 9, fig:fit-pieces-of-the-label. The pieces of doubt of the cylinder C05, from the line and from the shelf."""

import math

from _f3_09 import CYL_S, LINE, READ, REST, SO2, near, tint

from chb.figlib import FULL, figure

READING = CYL_S / math.sqrt(21) / SO2.b
FROM_LINE = SO2.u / SO2.b / math.sqrt(5)
BOTH = math.hypot(READING, FROM_LINE)
SHELF = 0.19                                                          # NIST TN 1900, example E18
ALL = math.hypot(BOTH, SHELF)
assert near(READING, 0.016, 3) and near(FROM_LINE, 0.016, 3) and near(BOTH, 0.023, 3) and near(ALL, 0.191, 3)
BARS = [("reading of C05", READING, "0.016", REST, 0.55), ("line of the standards", FROM_LINE, "0.016", LINE, 0.55),
        ("these two together", BOTH, "0.023", "#555555", 0.55), ("years on the shelf", SHELF, "0.19", READ, 0.45),
        ("all three together", ALL, "0.19", "#555555", 0.55)]


@figure("f3-09-pieces-of-the-label", size=(FULL, 2.0), kind="graph",
        alt="Five bars of uncertainty in micromoles per mole. The reading 0.016, the line 0.016, the two together 0.023. The years on "
            "the shelf 0.19, about eight times as long as the two together. All three together 0.19, hardly longer than the shelf.")
def pieces_of_the_label(c):
    k = 40.0                                                          # cm for 1 µmol/mol
    for i, (words, u, printed, col, light) in enumerate(BARS):
        y = -0.82 * i
        c.text((-0.15, y), words, pos="left", gap=0)
        c.polygon([(0, y - 0.26), (k * u, y - 0.26), (k * u, y + 0.26), (0, y + 0.26)], fill=tint(col, light), color=col, width=0.6)
        c.text((k * u + 0.15, y), printed + " µmol/mol", pos="right", gap=0)
    c.segment((0, 0.4), (0, -0.82 * 4 - 0.4), width=0.8)
