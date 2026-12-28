"""T6, Chapter 9, section 1, check question. One bead and the grains that come from it."""

# names
import math

from _t6 import page, says, words
from _t6_09 import bead, same

from chb.figlib import FULL, figure
# end

H = 2.7


@figure("t6-09-check-where-is-the-work", size=(FULL, H), kind="drawing",
        alt="On the left one bead of 4 millimetres, on the right the same mass as 64 grains of 1 millimetre. Below them a table. Outer surface: half a square centimetre and 2 square centimetres. Walls inside: 6.7 square metres in both. Work: 1 and 3.8.")
def way(c):
    page(c, FULL, H)
    bead(c, 6.2, 5.2, 1.12, spots=50)
    c.arrow((7.6, 5.2), (8.7, 5.2), width=2.2)
    for i in range(64):
        bead(c, 9.3 + 0.38 * (i % 8), 6.52 - 0.38 * (i // 8), 0.165, spots=4)
    rows = (("one bead of 4 mm", "64 grains of 1 mm"), ("0.50 cm²", "2.0 cm²"), ("6.7 m²", "6.7 m²"), ("1", "3.8"))
    for k, (a, b) in enumerate(rows):
        y = 3.2 - 0.62 * k
        words(c, 6.2, y, a)
        words(c, 10.65, y, b)
        if k:
            c.segment((0.3, y + 0.31), (13.1, y + 0.31), color="light", width=0.7)
            words(c, 0.3, y, ("", "outer surface", "walls inside", "work in one second")[k], pos="right", gap=0)
    same(64 * 4 * math.pi * 0.05 ** 2, 2.0, 1)
    says(c, 13.35, 0.4, "computed, for our bead")
