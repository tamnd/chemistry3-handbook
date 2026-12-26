"""P7, Chapter 11, fig:imp-data-two-spectra. The cell and the capacitor on one axis."""

from _p7 import OXIDIZED, page
from _p7_11 import CAPACITOR, CELL, dots, plane, say

from chb.figlib import FULL, MARK, figure

U = 0.42
SHOWN = [p for p in CAPACITOR if p[2] > -0.0005]


@figure("p7-11-data-two-spectra", size=(FULL, 2.75), kind="graph",
        alt="Right: one graph with equal scales in thousandths of an ohm, from 0 to 20. The arc of the cell lies far to the right, from 14 to 20, and the whole capacitor is a short stroke at the corner. "
            "Left: the corner twenty times as large, with the points of the capacitor, which climb from 0.14 on the axis to 0.22 and 0.59.")
def both(c):
    page(c, FULL, 2.75)
    lens = plane(c, 1.2, 1.2, 20 * U, (0, 0.27), (0, 0.6), (0, 0.1, 0.2), (0, 0.2, 0.4, 0.6), of="mohm")
    for _, a, b in SHOWN:
        c.circle(lens(a, b), 0.06, color=OXIDIZED, fill=OXIDIZED, width=0.4, layer=MARK)
    f = plane(c, 4.9, 2.9, U, (0, 20.4), (-1.4, 2.4), (0, 5, 10, 15, 20), (-1, 0, 1, 2), of="mohm", yl=["−1", "0", "1", "2"])
    c.segment(f(0, 0), f(20.4, 0), width=0.6)
    dots(c, f, CELL[5:], r=0.05)
    for _, a, b in SHOWN:
        c.circle(f(a, b), 0.03, color=OXIDIZED, fill=OXIDIZED, width=0.3, layer=MARK)
    p, q = f(0, 0), f(0.27, 0.6)
    a, b = lens(0, 0), lens(0.27, 0.6)
    c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, width=0.6)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, width=0.6)
    say(c, (b[0] + 0.2, b[1] - 0.2), "the corner, 20 times as large", gap=0)
    say(c, f(1.0, 0.95), "the capacitor, all of it", color=OXIDIZED, gap=0)
    say(c, f(16, -0.5), "the cell", pos="center", gap=0)
