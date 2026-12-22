"""F1, Chapter 8, fig:vec-rotation-table. The table of a turn by 30 degrees, column by column."""

import math

from _f1_08 import FIRST, SECOND

from chb.figlib import FULL, figure

C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
assert round(C, 3) == 0.866 and round(S, 3) == 0.5


@figure("f1-08-rotation-table", size=(FULL, 2.4), panels=2, kind="drawing",
        alt="Left: two unit arrows on squared paper, dashed, and the same arrows after a turn by 30 degrees. The first one lands at "
            "0.866, 0.5 and the second one at minus 0.5, 0.866. Right: a table of two columns. The first column has 0.866 and 0.5, the "
            "second one has minus 0.5 and 0.866.")
def rotation_table(left, right):
    k = 2.2
    left.fixed = right.fixed = 1.0
    left.grid(-k, 1.5 * k, 0, k, step=k / 2, color="light")
    left.arrow((0, 0), (k, 0), color=FIRST, width=1.0, dash="dashed")
    left.arrow((0, 0), (0, k), color=SECOND, width=1.0, dash="dashed")
    left.arrow((0, 0), (k * C, k * S), color=FIRST, width=2.2)
    left.arrow((0, 0), (-k * S, k * C), color=SECOND, width=2.2)
    left.angle((0, 0), (1, 0), (C, S), "30°", r=30)
    left.text((k * C, k * S), "(0.866, 0.5)", pos="above", gap=5, color=FIRST)
    left.text((-k * S, k * C), "(−0.5, 0.866)", pos="above", gap=13, color=SECOND)
    left.view(-2.9, 3.3, -0.3, 3.0)
    left.caption = "where the unit arrows go"
    for x, colour, head, numbers in ((0.0, FIRST, "first", ("0.866", "0.5")), (1.75, SECOND, "second", ("−0.5", "0.866"))):
        right.rounded_rect(x - 0.72, 0.35, x + 0.72, 2.05, 0.12, color=colour, width=1.3)
        right.text((x, 2.35), head, pos="center", gap=0, color=colour)
        for y, n in zip((1.6, 0.8), numbers, strict=True):
            right.text((x, y), n, pos="center", gap=0)
    right.view(-1.6, 3.2, -0.3, 3.0)
    right.caption = "the table: one column for each"
