"""P3, Chapter 5, fig:low-ice-3d, the still picture of interactive/p3-ice-rule-3d. A piece of ice: 27 oxygen atoms, and two hydrogen atoms at each."""

import math

from _p3_05 import OXYGEN, WORK, grey, page, tint, words

from chb.figlib import WIDE, figure

COLOURS = "real"
# the oxygen atoms around one of them, in angstrom, each with its kind of place; the four lines of each kind; the two lines of each atom that have its own hydrogen
ATOMS = ((0.0, 0.0, 0.0, 0), (-2.253, -1.301, -0.908, 2), (0.0, 2.602, -0.908, 2), (2.253, -1.301, -0.908, 2), (0.0, 0.0, 2.765, 3),
         (-2.253, -1.301, -3.673, 1), (-2.253, -1.301, 3.673, 1), (0.0, 2.602, -3.673, 1), (0.0, 2.602, 3.673, 1), (2.253, -1.301, -3.673, 1),
         (2.253, -1.301, 3.673, 1), (-4.506, 0.0, 0.0, 0), (-2.253, -3.902, 0.0, 0), (-2.253, 3.902, 0.0, 0), (2.253, -3.902, 0.0, 0),
         (2.253, 3.902, 0.0, 0), (4.506, 0.0, 0.0, 0), (0.0, 0.0, -4.581, 3), (-4.506, 2.602, -0.908, 2), (0.0, -5.203, -0.908, 2),
         (4.506, 2.602, -0.908, 2), (-4.506, 0.0, 2.765, 3), (-2.253, -3.902, 2.765, 3), (-2.253, 3.902, 2.765, 3), (2.253, -3.902, 2.765, 3),
         (2.253, 3.902, 2.765, 3), (4.506, 0.0, 2.765, 3))
LINES = (((0.0, 0.0, 2.765), (-2.253, -1.301, -0.908), (0.0, 2.602, -0.908), (2.253, -1.301, -0.908)),
         ((0.0, 0.0, 2.765), (-2.253, 1.301, -0.908), (0.0, -2.602, -0.908), (2.253, 1.301, -0.908)),
         ((-2.253, 1.301, 0.908), (0.0, -2.602, 0.908), (2.253, 1.301, 0.908), (0.0, 0.0, -2.765)),
         ((-2.253, -1.301, 0.908), (0.0, 2.602, 0.908), (2.253, -1.301, 0.908), (0.0, 0.0, -2.765)))
PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
PATTERN = "040115115122033425403115443"
TURN, TILT, SCALE, BOND = -6, -32, 0.68, 0.96 / 2.76


def place(p):
    """A point on the page and its depth. The long axis of the crystal stands upright."""
    a, b = math.radians(TURN), math.radians(TILT)
    x, y, z = p[0], p[2], -p[1]
    u, d = x * math.cos(a) + z * math.sin(a), z * math.cos(a) - x * math.sin(a)
    return 5.4 + SCALE * u, 3.85 + SCALE * (y * math.cos(b) - d * math.sin(b)), y * math.sin(b) + d * math.cos(b)


def pieces():
    """All sticks and balls with their depth, and a count of the hydrogen atoms near to each atom."""
    out, where = [], {tuple(round(v, 1) for v in a[:3]): i for i, a in enumerate(ATOMS)}
    for i, (*p, kind) in enumerate(ATOMS):
        mine = PAIRS[int(PATTERN[i])]
        out.append((place(p)[2], "O", place(p), i))
        for k, d in enumerate(LINES[kind]):
            q = [a + b for a, b in zip(p, d)]
            j = where.get(tuple(round(v, 1) for v in q))
            if j is not None and j > i:
                there = next(m for m, e in enumerate(LINES[ATOMS[j][3]]) if all(abs(a + b) < 0.02 for a, b in zip(d, e)))
                assert (k in mine) != (there in PAIRS[int(PATTERN[j])])          # one hydrogen on each line
                out.append(((place(p)[2] + place(q)[2]) / 2 - 0.4, "line", place(p), place(q)))
            if k in mine:
                h = place([a + BOND * b for a, b in zip(p, d)])
                out.append((h[2] - 0.05, "bond", place(p), h))
                out.append((h[2] + 0.05, "H", h, i))
    return sorted(out, key=lambda s: s[0])


@figure("p3-05-ice-rule-3d", size=(WIDE, 3.3), aspect="auto", kind="molecule-3d",
        alt="A piece of ice in space. Oxygen atoms in rings of six, joined by thin lines. On each line sits one small hydrogen atom, nearer to one end. One oxygen atom in the middle is marked, with its two near hydrogen "
            "atoms.")
def ice(c):
    page(c, WIDE, 3.3)
    for _, what, p, q in pieces():
        fog = 0.0
        if what == "line":
            c.segment(p[:2], q[:2], color="muted", width=0.7)
        elif what == "bond":
            long, r = math.dist(p[:2], q[:2]), 0.33 if p == place(ATOMS[0][:3]) else 0.27
            if long > r:                                                             # the stick starts at the rim of the ball
                start = tuple(a + (b - a) * r / long for a, b in zip(p[:2], q[:2]))
                c.segment(start, q[:2], color="ink", width=2.0)
        elif what == "O":
            fog = 0.35 if p[2] < -2.5 else 0.0
            c.circle(p[:2], 0.27 if q else 0.33, n=36, fill=WORK if q == 0 else tint(OXYGEN, 0.25 + fog), color="ink", width=0.8)
        else:
            c.circle(p[:2], 0.15, n=26, fill="white" if q else "#FDE68A", color="ink", width=0.7)
    words(c, 0.1, 8.05, "the blue oxygen atom has its two near hydrogen atoms in yellow", "mutedtext", pos="right", size="footnotesize")
    assert grey
