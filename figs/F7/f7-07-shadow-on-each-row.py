"""F7, Chapter 7, fig:apt-shadow. The set 12, 0, 2 as an arrow in the space of the classes, with its shadows on the three rows."""

import numpy as np
from _f7 import INVERSION
from _f7_07 import AMMONIA, DARK, HEAD, MIRROR, ROWS, TURN, page, row

from chb.figlib import FULL, figure

COLOURS = (TURN, MIRROR, INVERSION)


@figure("f7-07-shadow-on-each-row", size=(FULL, 3.2), kind="drawing",
        alt="Three axes at right angles, one for each row of ammonia, with marks at each row length. A thick dark arrow is the set 12, 0, 2. Dashed lines lead from its tip to the axes. Its shadows are 3 rows long on A1, 1 row on A2 and 4 rows on E.")
def shadow(c):
    page(c, FULL, 3.2)
    root = np.sqrt([k for k, _ in HEAD["C3v"]])
    unit = [root * np.array(ROWS["C3v"][r]) for r in AMMONIA]
    x = root * np.array((12, 0, 2))
    length = [float(x @ u) / float(u @ u) for u in unit]
    assert np.allclose(length, (3, 1, 4)) and np.allclose([u @ v for u, v in ((unit[0], unit[1]), (unit[0], unit[2]), (unit[1], unit[2]))], 0)

    way = (np.array((1.55, -0.42)), np.array((-1.1, -0.62)), np.array((0.0, 1.15)))        # the three rows on the page
    o = np.array((4.6, 2.35))

    def at(p):
        return tuple(o + sum(s * w for s, w in zip(p, way, strict=True)))

    a, b, e = length
    for k, (r, color, top) in enumerate(zip(AMMONIA, COLOURS, (3.6, 2.2, 4.6), strict=True)):
        end = [0, 0, 0]
        end[k] = top
        c.arrow(at((0, 0, 0)), at(end), color=color, width=1.3)
        end[k] = top + (0.3 if k == 0 else 0.35)
        c.label(at(end), row(r), pos="center", color=color, size="large")
        for j in range(1, int(length[k]) + 1):
            q = [0, 0, 0]
            q[k] = j
            c.circle(at(q), 0.07, fill=color, color=None)
        q = [0, 0, 0]
        q[k] = length[k]
        c.segment(at((0, 0, 0)), at(q), color=color, width=3.4)
    tip = (a, b, e)
    floor = (a, b, 0)
    for p, q in ((tip, (0, 0, e)), (tip, floor), (floor, (a, 0, 0)), (floor, (0, b, 0))):
        c.segment(at(p), at(q), color="muted", width=0.9, dash="dashed")
    c.arrow(at((0, 0, 0)), at(tip), color=DARK, width=2.6)
    c.text((at(tip)[0] + 0.25, at(tip)[1] + 0.1), "12, 0, 2", pos="right", gap=0, size="large")
    for k, (r, n, color) in enumerate(zip(AMMONIA, length, COLOURS, strict=True)):
        y = 4.6 - 0.95 * k
        c.label((10.6, y), row(r), pos="left", gap=0, color=color, size="large")
        for j in range(4):
            if j < round(n):
                c.segment((10.85 + 0.6 * j, y), (11.4 + 0.6 * j, y), color=color, width=4.0)
    c.text((11.9, 5.5), "shadows, in rows", size="small")
