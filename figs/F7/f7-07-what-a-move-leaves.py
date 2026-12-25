"""F7, Chapter 7, fig:apt-leaves. One turn of each class of the octahedron, seen along its axis, and the red pairs that it leaves."""

import numpy as np
from _f7_07 import DARK, EDGES, HEAD, POINT, SAME, TURN, WRONG, act, around, drawings, left, mark, math, move, octahedron, page, places
from _f7_groups import turn

from chb.figlib import FULL, figure

MOVES = {"E": None, "C3": (3, (1, 1, 1)), "C2'": (2, (1, 1, 0)), "C4": (4, (0, 0, 1)), "C2": (2, (0, 0, 1))}


@figure("f7-07-what-a-move-leaves", size=(FULL, 2.5), kind="drawing",
        alt="Five octahedra with numbered corners. The first one is not moved, and all fifteen pairs stay. Along the axis of a third of a turn one sees two rings of three corners, and no pair stays. Along the axis through two edges three pairs stay: 1 and 6, 2 and 3, 4 and 5. Along the axis of a quarter turn one pair stays, 1 and 6. For the half turn about the same axis three pairs stay: 1 and 6, 2 and 5, 3 and 4.")
def leaves(c):
    page(c, FULL, 2.5)
    for k, (many, name) in enumerate(HEAD["O"]):
        at = (1.35 + 2.69 * k, 3.75)
        c.label((at[0], 5.95), move(name, many), pos="center", color=TURN if MOVES[name] else SAME)
        if MOVES[name] is None:
            octahedron(c, (16, 14, 0.95, at), "BBBBBB", r=0.23, numbered=True)
            pairs = drawings("RRBBBB")
        else:
            n, way = MOVES[name]
            m = turn(n, way)
            pairs = left("RRBBBB", [places(m, POINT)])[0]
            z = np.array(way) / np.linalg.norm(way)
            up = np.array((0, 0, 1.0)) if abs(z[2]) < 0.9 else np.array((0, 1.0, 0))
            up = up - z * (up @ z)
            up = up / np.linalg.norm(up)
            across = np.cross(up, z)
            spot = {}
            for j, p in POINT.items():
                p = np.array(p)
                s = 1.0 + 0.45 * float(p @ z)
                spot[j] = ((at[0] + 0.86 * s * float(p @ across), at[1] + 0.86 * s * float(p @ up)), float(p @ z))
            for a, b in sorted(EDGES, key=lambda e: spot[e[0]][1] + spot[e[1]][1]):
                near = spot[a][1] + spot[b][1] > -1e-6
                c.segment(spot[a][0], spot[b][0], color=DARK if near else "muted", width=1.0 if near else 0.7)
            for j in sorted(spot, key=lambda j: spot[j][1]):
                p, d = spot[j]
                r = 0.23 + 0.03 * d
                if name in ("C4", "C2") and j == 6:
                    r = 0.36
                c.circle(p, r, fill="#A9C6F5", color=DARK, width=0.8)
                if not (name in ("C4", "C2") and j == 6):
                    c.text(p, str(j), size="small", tick=True)
            if name in ("C4", "C2"):
                c.text((at[0] + 0.36, at[1] - 0.29), "6", size="small", tick=True)
            around(c, at, 1.24, 60, 360 / n, TURN, 1.4)
            if name in ("C3", "C2'"):
                mark(c, at, n, 0.17)
            assert math.isclose(float(np.linalg.norm(act(m, way) - np.array(way))), 0, abs_tol=1e-6)
        c.label((at[0], 1.55), str(len(pairs)), pos="center", size="large", color=WRONG)
        words = [str(w.index("R") + 1) + str(w.rindex("R") + 1) for w in pairs[::-1]]
        c.text((at[0], 0.85), "all pairs" if len(pairs) == 15 else "none" if not pairs else ", ".join(f"{w[0]} {w[1]}" for w in words), size="small")
    c.text((0.1, 0.25), "In red: how many pairs stay. Under it: which corners are the red ones.", pos="right", gap=0, size="small", color="mutedtext")
