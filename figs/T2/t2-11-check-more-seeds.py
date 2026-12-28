"""T2, Chapter 11, fig:scd-check-more-seeds. Four answers for the width of the crystals, drawn to one scale."""

from _t2 import page, words
from _t2_11 import crystal
from chb.figlib import WIDE, figure


@figure("t2-11-check-more-seeds", size=(WIDE, 2.2), kind="drawing",
        alt="Four crystals in a row, drawn to one scale, with the letters A to D and the widths 2.15, 1.00, 0.46 and 0.10 millimetres.")
def views(c):
    page(c, WIDE, 2.2)
    scale = 1.15
    for x, name, v in ((1.8, "A", 2.15), (4.95, "B", 1.0), (7.4, "C", 0.46), (9.5, "D", 0.10)):
        crystal(c, x, 2.7, scale * v)
        words(c, x, 4.9, name)
        words(c, x, 1.0, f"{v:.2f} mm" if v < 0.9 else ("2.15 mm" if v > 2 else "1.00 mm"))
    assert round(10 ** (-1 / 3), 2) == 0.46
