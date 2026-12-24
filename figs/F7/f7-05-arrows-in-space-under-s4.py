"""F7, Chapter 5, fig:mtx-s4. Methane with three arrows: at the start, after the quarter turn, and after the mirror."""

import numpy as np
from _f7 import IMPROPER, MIRROR, TURN, axis, page
from _f7_01 import BOX, MARKED, methane
from _f7_05 import Z, arrows3, improper, matrix, spot3, turn

from chb.figlib import FULL, figure

WAY = (-32, 20, 0.98)


@figure("f7-05-arrows-in-space-under-s4", size=(FULL, 2.7), kind="molecule-3d",
        alt="Three cubes with methane in them and three arrows from the middle. At the start x points at the reader, y to the right and z up. After the quarter turn about the upright axis the hydrogen atoms stand in the four other corners, x points to the right and y away from the reader. After the mirror across the axis they stand in the right corners again, and z points down. Beside them stands the square of nine numbers.")
def improper_turn(c):
    page(c, FULL, 2.7)
    steps = (np.eye(3), np.array(turn(4)), np.array(improper(4)))
    for k, m in enumerate(steps):
        at = (1.75 + 3.6 * k, 3.3)
        v = (*WAY, at)
        for i, p in enumerate(BOX):
            for q in BOX[i + 1:]:
                if sum(a != b for a, b in zip(p, q, strict=True)) == 1:
                    c.segment(spot3(p, v)[0], spot3(q, v)[0], color="light", width=0.7)
        places = [tuple(np.array(m) @ np.array(p)) for p in MARKED]
        parts = methane(c, v, [(p[1], p[2], p[0]) for p in places], 1.0)
        parts += axis(c, (0, 1, 0), 4, *v, half=1.65, improper=k == 2)
        parts += arrows3(c, v, m, 1.3, width=2.1, names=("x", "y", ""))
        for _, draw in sorted(parts, key=lambda part: part[0]):
            draw()
        tip = spot3(1.3 * m[:, 2], v)[0]
        c.label((tip[0] + 0.25, tip[1]), "z", pos="center", size="small", color=Z)
        fits = {tuple(np.round(p).astype(int)) for p in places} == set(MARKED)
        assert fits == (k != 1)
        c.text((at[0], 0.6), ("the start", "after the quarter turn", "after the mirror")[k], size="small", tick=True)
    matrix(c, (11.95, 3.3), steps[2], cell=(0.7, 0.6), heads=("x", "y", "z"))
    c.label((11.95, 5.0), "S_4", pos="center", color=IMPROPER)
    assert TURN != MIRROR
