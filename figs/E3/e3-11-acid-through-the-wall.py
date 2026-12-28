"""E3, Chapter 11, fig:hur-acid-wall. The whole acid passes the wall of a cell, the ion does not."""

from _e3_07 import atom
from _e3_11 import ACID, COMPUTED, FAT_LIGHT, FULL, HEAT, INK, cross, figure, page, words


@figure("e3-11-acid-through-the-wall", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Left, outside of the cell: HA in balance with a proton and A minus. In the middle, the oily wall. An arrow takes HA through "
            "the wall. A minus stops at it, with a cross. Inside HA splits into a proton and A minus. A pump in the wall pushes "
            "protons out again and is paid for with energy.")
def wall(c):
    page(c, FULL, 2.7)
    c.polygon([(5.3, 0.3), (6.7, 0.3), (6.7, 5.95), (5.3, 5.95)], fill=FAT_LIGHT, color=None)
    for x in (5.3, 6.7):
        c.segment((x, 0.3), (x, 5.95), color=INK, width=1.4)
    words(c, 2.6, 6.45, "outside: sour")
    words(c, 6.0, 6.45, "the oily wall")
    words(c, 10.0, 6.45, "inside: pH near 7")
    atom(c, 2.0, 4.9, "HA", COMPUTED)
    c.arrow((2.5, 4.9), (8.3, 4.9), color=COMPUTED, width=2.0)
    words(c, 3.8, 5.25, "no charge", color=COMPUTED)
    atom(c, 8.8, 4.9, "HA", COMPUTED)
    c.arrow((1.9, 4.5), (1.9, 3.5), color="muted")
    c.arrow((2.1, 3.5), (2.1, 4.5), color="muted")
    atom(c, 2.0, 3.1, "H^+ + A^-")
    c.arrow((3.05, 3.1), (5.1, 3.1), color=HEAT, width=1.8)
    cross(c, 5.3, 3.1, 0.2)
    words(c, 3.95, 3.45, "a charge", color=HEAT)
    c.arrow((8.8, 4.5), (8.8, 3.5), color=INK, width=1.6)
    atom(c, 8.8, 3.1, "H^+ + A^-", ACID)
    words(c, 9.15, 4.0, "it splits", pos="right")
    c.circle((6.0, 1.3), 0.5, fill="white", color=ACID, width=1.6)
    words(c, 6.0, 1.3, "pump", color=ACID, size="footnotesize")
    c.path([(8.3, 2.75), (8.0, 1.6), (6.55, 1.3)], color=ACID, width=1.8, arrow="->")
    c.arrow((5.45, 1.3), (3.2, 1.3), color=ACID, width=1.8)
    atom(c, 2.85, 1.3, "H^+", ACID)
    words(c, 8.5, 1.3, "each proton out", pos="right")
    words(c, 8.5, 0.85, "costs the cell energy", pos="right")
