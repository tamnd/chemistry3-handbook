"""S14, Chapter 3, fig:brg-angle-table. The angles of three reflections and their sines, with bars."""

import math

from _s14 import table
from _s14_03 import RAY, page, tint

from chb.figlib import FULL, figure

ANGLES = (11.2, 23.0, 35.8)
SINES = [math.sin(math.radians(a)) for a in ANGLES]
assert [f"{s:.3f}" for s in SINES] == ["0.194", "0.391", "0.585"]


@figure("s14-03-angle-table", size=(FULL, 1.7), kind="graph",
        alt="A table with three rows. The angles 11.2, 23.0 and 35.8 degrees have the sines 0.194, 0.391 and 0.585. Bars beside the sines are made of one, two and three equal pieces, up to a small rest.")
def angle_table(c):
    page(c, FULL, 1.7)
    rows = [(str(n), rf"${a:.1f}°$", rf"${s:.3f}$", None) for n, (a, s) in enumerate(zip(ANGLES, SINES), 1)]
    table(c, 0.2, 4.1, (2.5, 2.3, 2.3, 5.95), rows, heads=("reflection", "angle", "sine", "the sine as a bar"), high=1.0, head=0.8)
    for k, s in enumerate(SINES):
        y = 4.1 - 0.8 - 0.5 - 1.0 * k
        u = 8.9
        c.path([(7.6, y - 0.24), (7.6 + u * s, y - 0.24), (7.6 + u * s, y + 0.24), (7.6, y + 0.24)], closed=True, color=RAY, width=0.9, fill=tint(RAY, 0.7))
        for m in range(1, k + 1):
            c.segment((7.6 + u * SINES[0] * m, y - 0.24), (7.6 + u * SINES[0] * m, y + 0.24), color=RAY, width=1.2)
