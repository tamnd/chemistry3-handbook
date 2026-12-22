"""P2, Chapter 8, fig:pro-ph-and-poh. Five solutions, and in each of them pH and pOH fill the same length of 14."""

import math

from _p2_08 import ACID, BASE, KW

from chb.figlib import FULL, figure, tint


def strong(acid):
    """The pH of a strong acid (or, with a minus sign, of a strong base), with the ions of the water."""
    return -math.log10((acid + math.sqrt(acid * acid + 4 * KW)) / 2)


ROWS = (("strong acid, 1 mol/L", strong(1.0), "0", "14.00"), ("strong acid, 0.010 mol/L", strong(0.010), "2.00", "12.00"),
        ("pure water", strong(0.0), "7.00", "7.00"), ("lime water, 0.040 mol/L", strong(-0.040), "12.60", "1.40"),
        ("strong base, 1 mol/L", strong(-1.0), "14.00", "0"))
assert [round(p, 1) for _, p, _, _ in ROWS] == [0, 2, 7, 12.6, 14]


@figure("p2-08-ph-and-poh", size=(FULL, 2.0), kind="graph",
        alt="Five bars of the same length, 14. In each bar the left part is the pH and the right part is the pOH. For a strong acid with 1 mole "
            "in a litre the whole bar is pOH. For acid of 0.010 it is 2 and 12, for pure water 7 and 7, for lime water 12.60 and 1.40, and "
            "for a strong base with 1 mole in a litre the whole bar is pH.")
def ph_and_poh(c):
    x0, unit = 6.8, 0.95
    for i, (name, p, left, right) in enumerate(ROWS):
        y = 6.0 - 1.35 * i
        c.text((x0 - 0.3, y + 0.45), name, pos="left", gap=0)
        for a, b, colour, word in ((0, p, ACID, left), (p, 14, BASE, right)):
            if b - a > 0.05:
                c.polygon([(x0 + unit * a, y), (x0 + unit * b, y), (x0 + unit * b, y + 0.9), (x0 + unit * a, y + 0.9)], fill=tint(colour, 0.75),
                          color=colour, width=0.9)
                c.label((x0 + unit * (a + b) / 2, y + 0.45), word, pos="center")
    c.text((x0, 7.5), "pH", pos="right", gap=0, color=ACID)
    c.text((x0 + 14 * unit, 7.5), "pOH", pos="left", gap=0, color=BASE)
