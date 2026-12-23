"""F1, Chapter 10, fig:wav-ans-pascal. One line split in two, three times, by the same step."""

from itertools import pairwise

from _f1_10 import SECOND

from chb.figlib import WIDE, figure

ROWS = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
assert all([a + b for a, b in zip([0, *u], [*u, 0], strict=True)] == v for u, v in pairwise(ROWS))


@figure("f1-10-ans-pascal", size=(WIDE, 2.6), kind="drawing",
        alt="A tree in four rows. One line at the top splits into two, these into three with the weights 1, 2 and 1, and these into four with the weights 1, "
            "3, 3 and 1. Neighbours are always 7.1 Hz apart.")
def ans_pascal(c):
    gap, drop = 2.4, 1.7
    for r, row in enumerate(ROWS):
        y = -r * drop
        for k, w in enumerate(row):
            x = (k - r / 2) * gap
            c.segment((x, y), (x, y + 0.24 * w), color=SECOND, width=4)
            c.text((x, y + 0.12), str(w), pos="right", gap=5)
            if r < 3:
                for s in (-1, 1):
                    c.segment((x, y - 0.08), (x + s * gap / 2, y - drop + 0.24 * ROWS[r + 1][k + (s + 1) // 2] + 0.05), color="muted", width=0.6)
        c.text((-6.2, y + 0.12), ("one tone", "one hydrogen", "two hydrogens", "three hydrogens")[r], pos="right", gap=0)
    c.arrow((gap / 2, -3 * drop - 0.35), (1.5 * gap, -3 * drop - 0.35), both=True, width=0.7)
    c.text((gap, -3 * drop - 0.35), "7.1 Hz", pos="below", gap=3)
    c.view(-6.4, 5.0, -6.3, 0.6)
