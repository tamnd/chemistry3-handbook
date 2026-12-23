"""O1, Chapter 11, fig:cjg-diene-turns. The middle bond of buta-1,3-diene at three angles: the still picture of the moving figure."""

import math

import numpy as np
from _o1_11 import FIRST, SECOND, hull, mol, page, words

from chb import molecule as mo
from chb.figlib import FULL, figure, models

H = 2.2
COLOURS = "real"
MIDDLE = "#6D5BA8"


def turned(places, angle):
    """The places of the atoms after a turn of the half with atoms 3 and 4 about the middle bond. angle 180 is the flat zigzag."""
    p = np.array(places, float)
    a, u = p[1], (p[2] - p[1]) / np.linalg.norm(p[2] - p[1])
    q = math.radians(angle - 180)
    for i in (3, 7, 8, 9):                       # carbon 4 and the hydrogen atoms at carbon 3 and 4
        v = p[i] - a
        p[i] = a + v * math.cos(q) + np.cross(u, v) * math.sin(q) + u * np.dot(u, v) * (1 - math.cos(q))
    v = np.array([0.0, 0.0, 1.0])
    return p, v, v * math.cos(q) + np.cross(u, v) * math.sin(q)


def lobes(c, p, pair, up, colour, turn, tilt, scale, at):
    t, s = np.linspace(0, 2 * np.pi, 24, endpoint=False), np.linspace(0, np.pi, 13)
    a, b = p[pair[0]], p[pair[1]]
    along = (b - a) / np.linalg.norm(b - a)
    side, half, out = np.cross(along, up), np.linalg.norm(b - a) / 2 + 0.4, []
    for k in (1, -1):
        mid = (a + b) / 2 + 0.85 * k * up
        pts = [mid + half * math.cos(q) * along + math.sin(q) * (0.4 * math.cos(r) * side + 0.42 * math.sin(r) * up) for q in s for r in t]
        flat = [models._place(x, turn, tilt, at, scale)[0] for x in pts]
        out.append((models._place(mid, turn, tilt, at, scale)[1], lambda h=hull(flat): c.polygon(h, fill=colour, color=None, opacity=0.42)))
    return out


@figure("o1-11-diene-turns", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Buta-1,3-diene three times. At 180 degrees the molecule is a flat zigzag and the two clouds stand side by side, and a third cloud over the middle bond joins them. At 90 degrees one half stands "
            "across the other and the clouds cross, with nothing over the middle bond. At 0 degrees it is flat again and joined, with both ends on one side.")
def turns(c):
    page(c, FULL, H)
    m = mol("buta-1-3-diene")
    places = mo.solid(m)[1]
    for x, angle, text in ((2.4, 180, "flat, a zigzag"), (6.9, 90, "crossed"), (11.1, 0, "flat, a hook")):
        p, up, over = turned(places, angle)
        view = (18, -58, 0.8, (x, 3.3))
        more = lobes(c, p, (0, 1), up, FIRST, *view) + lobes(c, p, (2, 3), over, SECOND, *view)
        if angle != 90:                          # the overlap across the middle bond, as in the moving figure
            mid = up + over * (-1 if np.dot(up, over) < 0 else 1)
            more += lobes(c, p, (1, 2), mid / np.linalg.norm(mid), MIDDLE, *view)
        models.molecule(c, m, *view, xyz=p, more=more)
        words(c, x, 1.0, f"{angle}°")
        words(c, x, 0.5, text, "mutedtext")
