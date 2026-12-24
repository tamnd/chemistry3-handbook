"""F7, Chapter 3, fig:fbd-diene-pair. The two forms of penta-2,3-diene, and the view along the line of its three carbon atoms."""

import math

import numpy as np
from _f7 import MIRROR
from _f7_02 import read
from _f7_03 import RED, page, shown, symbols

from chb.figlib import FULL, figure


def placed():
    """The molecule with the line C=C=C along the direction x of the page."""
    mol, xyz = read("penta-2-3-diene")
    names = symbols((mol, xyz))
    carbon = [k for k, s in enumerate(names) if s == "C"]
    middle = min(carbon, key=lambda k: np.linalg.norm(xyz[k]))
    near = sorted((k for k in carbon if k != middle), key=lambda k: np.linalg.norm(xyz[k] - xyz[middle]))
    x = xyz[near[0]] - xyz[near[1]]
    x = x / np.linalg.norm(x)
    y = np.array([0.0, 1, 0]) - x * x[1]
    y = y / np.linalg.norm(y)
    frame = np.array([x, y, np.cross(x, y)])
    out = (xyz - xyz[middle]) @ frame.T
    return mol, out, names, near[:2]


@figure("f7-03-penta-2-3-diene-pair", size=(FULL, 3.0), kind="molecule-3d",
        alt="Upper row: penta-2,3-diene and its mirror picture on the two sides of a broken line. Lower row: each of them seen along the line of the three carbon atoms, as a circle with bonds to CH3 and H at the front, thick, and at the back, thin. In the left picture the way from the front CH3 to the back CH3 is a quarter turn to one side, in the right picture to the other side.")
def pair(c):
    page(c, FULL, 3.0)
    mol, xyz, names, ends = placed()
    c.segment((6.73, 0.9), (6.73, 7.3), color=MIRROR, width=1.6, dash="dashed")
    hands = []
    for x, s in ((3.4, 1), (10.06, -1)):
        q = xyz * [s, 1, 1]
        shown(c, (mol, q), (s * 14, 16, 0.6, (x, 5.7)))
        front = max(ends, key=lambda k: s * q[k][0])                             # seen from the end beside the mirror
        eye = np.sign(q[front][0])
        o, r, angles = (x, 2.3), 1.0, {}
        for k in ends:
            for j, p in enumerate(q):
                if j not in ends and 0.9 < np.linalg.norm(p - q[k]) < 1.6 and not (names[j] == "C" and np.linalg.norm(p) < 0.1):
                    angles[k, "CH" if names[j] == "C" else "H"] = math.atan2(p[1], -eye * p[2])
        assert len(angles) == 4
        for (k, kind), a in sorted(angles.items(), key=lambda t: t[0][0] == front):
            start = 0.0 if k == front else 0.42
            c.segment((o[0] + start * math.cos(a), o[1] + start * math.sin(a)), (o[0] + r * math.cos(a), o[1] + r * math.sin(a)), color="ink" if k == front else "muted", width=2.2 if k == front else 1.2)
            c.label((o[0] + 1.32 * math.cos(a), o[1] + 1.25 * math.sin(a)), r"\mathrm{CH_3}" if kind == "CH" else r"\mathrm{H}", pos="center", color="ink" if k == front else "muted")
        c.circle(o, 0.42, color="ink", width=1.3)
        a, b = (math.degrees(angles[k, "CH"]) for k in (front, next(e for e in ends if e != front)))
        by = (b - a + 180) % 360 - 180
        assert abs(abs(by) - 90) < 3, by
        hands.append(by > 0)
        t = np.radians(np.linspace(a + 0.22 * by, a + 0.78 * by, 20))
        c.path([(o[0] + 1.25 * math.cos(u), o[1] + 1.25 * math.sin(u)) for u in t], color=RED, width=1.8, arrow="->")
        c.text((x, 0.35), "a quarter to the left" if by > 0 else "a quarter to the right", size="small")
    assert hands[0] != hands[1]
