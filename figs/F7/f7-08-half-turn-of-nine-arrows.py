"""F7, Chapter 8, fig:wig-half-turn. The nine arrows before the half turn in grey, and after it in colour."""

import numpy as np
from _f7 import TURN, page
from _f7_05 import WATER as MOVES
from _f7_08 import WATER, X, Y, Z, ball_and_stick, from_edge, mark, spot3

from chb.figlib import FULL, figure


@figure("f7-08-half-turn-of-nine-arrows", size=(FULL, 2.6), kind="drawing",
        alt="Water before and after the half turn about the upright axis. Before it, H1 is on the left and H2 on the right, and each atom has its arrows x, y and z. After it, H2 is on the left and H1 on the right. All arrows x and y point the other way, and the arrows z point up as before. Grey arrows show how they were. The oxygen atom has a green ring, because it stayed.")
def half_turn(c):
    page(c, FULL, 2.6)
    for k, name in enumerate(("E", "C2")):
        m, v = MOVES[name], (28, 18, 1.95, (3.2 + 7.1 * k, 3.75))
        parts = []
        low, top = spot3((0, 0, -1.0), v)[0], spot3((0, 0, 1.0), v)[0]
        parts.append((-9, lambda low=low, top=top: c.segment(low, top, color=TURN, width=1.1)))
        parts.append((-9, lambda top=top: mark(c, (top[0], top[1] + 0.16), 2)))
        for j, p in enumerate(WATER):
            q = m @ np.array(p)
            for color, word, way in zip((X, Y, Z), "xyz", np.eye(3), strict=True):
                if k:
                    (a, z), (b, w) = spot3(q, v), spot3(q + 0.55 * way, v)
                    a, b = from_edge(a, b, 0.3 if j == 0 else 0.24)
                    parts.append((max(z, w) - 0.05, lambda a=a, b=b: c.arrow(a, b, color="muted", width=1.0, dash="dashed")))
                (a, z), (b, w) = spot3(q, v), spot3(q + 0.55 * (m @ way), v)
                a, b = from_edge(a, b, 0.3 if j == 0 else 0.24)
                parts.append((max(z, w) - 0.02, lambda a=a, b=b, color=color: c.arrow(a, b, color=color, width=2.0)))
                end = (b[0] + {"x": -0.22, "y": -0.32, "z": -0.2}[word], b[1] + {"x": -0.08, "y": 0.2, "z": 0.0}[word])
                if j == 0 and k == 0:
                    parts.append((99, lambda end=end, word=word, color=color: c.label(end, word, pos="center", size="small", color=color)))
        at = ball_and_stick(c, v, "OHH", [m @ np.array(p) for p in WATER], [(0, 1), (0, 2)], size=1.2, more=parts, ring=(0,) if k else ())
        for j in (1, 2):
            c.label((at[j][0] + 0.1, at[j][1] - 0.62), rf"\mathrm{{H{j}}}", pos="center", size="small", color="mutedtext")
        c.text((v[3][0], 0.35), ("before", "after")[k], tick=True)
    c.arrow((6.1, 3.6), (7.4, 3.6), color=TURN, width=1.5)
    c.label((6.75, 4.0), "C_2", pos="center", color=TURN)
    assert np.allclose(MOVES["C2"] @ np.array(WATER[1]), WATER[2])
