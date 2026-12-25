"""P7, Chapter 11, fig:imp-measured-cell-named. All points of the first cell, with names."""

from _p7 import OXIDIZED, page
from _p7_11 import CELL, METAL, WATER, dots, plane, say

from chb.figlib import FULL, figure

U = 0.84


@figure("p7-11-measured-cell-named", size=(FULL, 3.55), kind="graph",
        alt="All forty-four points of the cell with the same scale on both axes, in thousandths of an ohm. The fastest five lie far below the axis, down to -5.8 at 10,000 hertz, with the name wires. The curve crosses the axis at 14.0 near 1500 hertz, "
            "with the name liquid, foils, contacts. An arc with its top at 212 hertz has the name steps beside layers, and a line that climbs to 0.05 hertz has the name a walk.")
def named(c):
    page(c, FULL, 3.55)
    f = plane(c, 1.35, 1.2, U, (13, 20.4), (-6, 2.2), range(13, 21), (-6, -4, -2, 0, 2), of="mohm", yl=["−6", "−4", "−2", "0", "2"])
    c.segment(f(13, 0), f(20.4, 0), width=0.7)
    dots(c, f, CELL[:7], color=METAL)
    dots(c, f, CELL[7:28], color=OXIDIZED)
    dots(c, f, CELL[28:], color="accent")
    c.circle(f(13.96, 0), 0.17, color=WATER, width=1.4)
    at = {round(p[0], 2): p for p in CELL}

    def mark(near, words, pos, gap=5):
        k = min(at, key=lambda q: abs(q - near))
        assert abs(k / near - 1) < 0.02, (k, near)
        say(c, f(*at[k][1:]), words, pos=pos, gap=gap)
    mark(10000, "10,000 Hz", "right")
    mark(1587, "1587 Hz", "below right", 7)
    mark(211.6, "212 Hz", "above")
    mark(2.82, "2.8 Hz", "below", 8)
    mark(0.05, "0.05 Hz", "above left", 3)
    for y, lines, ink in ((8.3, ("the arc: steps", "beside their layers"), OXIDIZED), (6.85, ("the line:", "something walks"), "accent"),
                          (5.4, ("the crossing: liquid,", "foils, contacts"), WATER), (2.35, ("the wires:", "current behind"), METAL)):
        for n, w in enumerate(lines):
            say(c, (8.75, y - 0.44 * n), w, color=ink)
