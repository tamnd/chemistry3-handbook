"""F7, Chapter 5, fig:mtx-hand. The box on the three arrows, at the start, after a turn and after a mirror."""

import numpy as np
from _f7 import INVERSION, MIRROR, TURN, page
from _f7_05 import X, Z, arrows3, spot3, turn
from _f7_groups import det, mirror

from chb.figlib import FULL, figure

WAY = (32, 24, 1.55)
STEPS = (("the start", np.eye(3), "ink"), ("after a turn", np.array(turn(4)), TURN), ("after a mirror", np.array(mirror((0, 1, 0))), MIRROR))


@figure("f7-05-sign-of-the-volume", size=(FULL, 2.5), kind="drawing",
        alt="Three boxes with the arrows x, y and z as edges. A bent arrow round the tip of z leads from x to y. At the start and after a turn it goes against the clock, seen from the tip of z, and the volume is plus 1. After a mirror y points to the other side, the bent arrow goes with the clock, and the volume is minus 1.")
def hand(c):
    page(c, FULL, 2.5)
    for k, (words, m, color) in enumerate(STEPS):
        at = (2.1 + 4.6 * k, 2.6)
        v = (*WAY, at)
        middle = m @ np.array([0.5, 0.5, 0.5])
        for i in range(3):
            for a in (0, 1):
                for b in (0, 1):
                    if a or b:
                        p = np.zeros(3)
                        p[(i + 1) % 3], p[(i + 2) % 3] = a, b
                        q = p.copy()
                        q[i] = 1
                        c.segment(spot3(m @ p - middle, v)[0], spot3(m @ q - middle, v)[0], color="muted", width=0.8)
        for _, draw in sorted(arrows3(c, v, m, 1.0, start=-middle, names=("x", "y", "")), key=lambda part: part[0]):
            draw()
        bow = [spot3(m @ np.array([0.42 * np.cos(t), 0.42 * np.sin(t), 1.0]) - middle, v)[0] for t in np.linspace(0.1, np.pi / 2 - 0.1, 20)]
        c.path(bow, color=INVERSION if k == 2 else X, width=1.5, arrow="->")
        top = spot3(m @ np.array([0, 0, 1.0]) - middle, v)[0]
        c.label((top[0] - 0.28, top[1] - 0.12) if k == 1 else (top[0], top[1] + 0.25), "z", pos="center", size="small", color=Z)
        volume = round(det(m))
        assert volume == (-1 if k == 2 else 1)
        c.label((at[0], 5.65), rf"\det = {volume:+d}", pos="center", color=color)
        c.text((at[0], 0.45), words, size="small", tick=True)
