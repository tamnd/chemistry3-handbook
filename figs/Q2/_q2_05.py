"""Shared by the figures of Q2, Chapter 5: the walk to a pass and the way down on the test surface, small lands in space, molecules with arrows,
and the tables of data/Q2/ammonia-turn and data/Q2/ring-flip.

The rules are those of examples/Q2/pass. The surface itself is the one of Chapter 4 (_q2_04.py).
"""

import functools

from _q2_04 import (AMMONIA, BACK, BAD, BOHR, FORCE, FULL, GOOD, HF, HYBRID, INK, KJ, LEFT, MB, MEASURED, MIDDLE, RIGHT, SLOPE, STRUT, WAVE, Camera, ball, bar,
                    box, by_others, card, computed, figure, frame, height, inside, land, lines, math, measured, np, num, page, pl, rows, table, tint, track)

from chb.figlib import MAIN, MARK

HIGH, LOW = (-0.82200156, 0.62431280), (0.21248658, 0.29298833)
VALLEYS = {"left": (-0.55822363, 1.44172584), "middle": (-0.05001083, 0.46669410), "right": (0.62349940, 0.02803776)}
VALLEY_COLOR = {"left": LEFT, "middle": MIDDLE, "right": RIGHT}
PASS = "#7C3AED"


def hessian(x, y):
    _, _, _, xx, xy, yy = MB.surface(x, y)
    return np.array([[xx, xy], [xy, yy]])


def slope(x, y):
    return np.array(MB.surface(x, y)[1:3])


def split(x, y):
    """The two curvatures and the soft and the stiff direction."""
    b, v = np.linalg.eigh(hessian(x, y))
    return b, v[:, 0], v[:, 1]


def uphill(p, radius=0.1):
    """One step of examples/Q2/pass: up along the soft direction, down along the stiff one."""
    b, soft, stiff = split(*p)
    g = slope(*p)
    s = soft * (soft @ g) / abs(b[0]) - stiff * (stiff @ g) / abs(b[1])
    n = np.linalg.norm(s)
    return s * min(1.0, radius / n) if n > 0 else s


def climb(p, radius=0.1, most=200):
    path = [np.array(p, float)]
    while len(path) <= most:
        if np.linalg.norm(slope(*path[-1])) < 1e-3:
            return path, True
        path.append(path[-1] + uphill(path[-1], radius))
    return path, False


def end_of(p):
    """The name of the pass or the valley at a place, or nothing."""
    for name, q in {"high pass": HIGH, "low pass": LOW, **VALLEYS}.items():
        if math.hypot(p[0] - q[0], p[1] - q[1]) < 0.02:
            return name
    return None


@functools.lru_cache(maxsize=None)
def down(top, side, piece=0.01):
    """The steepest way down from a pass, in pieces of the same length."""
    soft = split(*top)[1]
    if soft[0] > 0:
        soft = -soft
    p = np.array(top) + side * piece * soft
    path = [np.array(top), p]
    while True:
        g = slope(*p)
        half = p - piece / 2 * g / np.linalg.norm(g)
        g = slope(*half)
        q = p - piece * g / np.linalg.norm(g)
        if height(*q) >= height(*p):
            return path
        p = q
        path.append(p)


def roll(top, side, push=0.02, dt=2e-4, n=6000):
    """A ball of mass 1 without friction, from rest a little beside the pass."""
    soft = split(*top)[1]
    if soft[0] > 0:
        soft = -soft
    p, v = np.array(top) + side * push * soft, np.zeros(2)
    path, a = [p], -slope(*p)
    for _ in range(n):
        v = v + dt / 2 * a
        p = p + dt * v
        a = -slope(*p)
        v = v + dt / 2 * a
        path.append(p)
    return np.array(path)


def bead(c, p, r=0.2):
    """The ball that rolls on a land."""
    c.circle(p, r, color="#92400E", fill="#F59E0B", width=1.0, layer=MARK)


def umbrella(c, at, h=38.0, scale=0.012, turn=0.0, tilt=14.0, bond=101.0, rn=0.36, rh=0.27, spin=8.0, arrows=0.0, color=BAD, mass=(14.0, 1.0)):
    """Ammonia from the side, computed as four places in pm: h is the height of the nitrogen atom over the plane of the three hydrogen atoms.
    The middle of the mass is at `at`; `turn` turns the whole picture. `arrows` gives the length in cm of an arrow at each atom for the umbrella motion."""
    d, a, t = math.sqrt(bond ** 2 - h ** 2), math.radians(tilt), math.radians(turn)
    back = 3 * mass[1] * h / (mass[0] + 3 * mass[1])       # the nitrogen atom is this far from the middle of the mass
    turns = [math.radians(spin + 120 * i) for i in range(3)]
    xyz = [np.array([0.0, 0.0, back])] + [np.array([d * math.cos(a), d * math.sin(a), back - h]) for a in turns]

    def place(q):
        x, y = q[0], q[2] * math.cos(a) + q[1] * math.sin(a)
        return np.asarray(at, float) + scale * np.array([x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)])

    spots = [place(q) for q in xyz]
    order = sorted(range(4), key=lambda i: -xyz[i][1])
    for i in order:
        if i:
            c.segment(spots[0], spots[i], color="#475569", width=3.0)
    for i in order:
        if arrows:
            s = -1 if i else 3 * mass[1] / mass[0]
            v = np.array([0, 0, s * arrows / scale])
            q = place(xyz[i] + v) - spots[i]
            u = q / np.linalg.norm(q)
            r = rh if i else rn
            c.arrow(spots[i] + r * u, spots[i] + r * u + q, color=color, width=2.0)
        ball(c, spots[i], "H" if i else "N", rh if i else rn)
    return spots


def patch(c, camera, f, at, k=1.25, n=18, color="#3B82F6", light=lambda z: 0.62 + 0.25 * z, x=(-1, 1), y=(-1, 1)):
    """A piece of land z = f(x, y) in space, and the function that gives the place on the page."""
    def place(u, v, up=0.0):
        return np.asarray(at, float) + k * np.asarray(camera.project(np.array([u, v, f(u, v) + up])))[:2]

    s, t = np.linspace(*x, n + 1), np.linspace(*y, n + 1)
    cells = []
    for i in range(n):
        for j in range(n):
            q = [(s[i + a], t[j + b]) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            u, v = np.mean(q, axis=0)
            z = f(u, v)
            cells.append((float(camera.depth(np.array([u, v, z]))), z, [place(*w) for w in q]))
    for _, z, q in sorted(cells, key=lambda w: w[0]):
        c.polygon(q, color=tint(color, 0.35), fill=tint(color, min(0.95, max(0.1, light(z)))), width=0.3)
    return place


# The invented land of the paper lab: a bowl with three hollows and a hill in the middle. Units: one field, one metre
HOLLOWS = ((-64, 2.0, 6.7, 3.2), (-56, 6.9, 6.4, 3.8), (-50, 5.0, 1.8, 3.8), (26, 4.1, 5.0, 1.6), (9, 2.3, 3.7, 2.0))
SHEET = {"P": (2.12, 6.61), "Q": (6.73, 6.26), "R": (4.97, 2.02)}
SHEET_PASSES = {"PQ": (4.42, 6.76), "QR": (5.98, 4.05), "PR": (2.96, 4.08)}
SHEET_PEAK = (4.04, 4.85)


def sheet(x, y):
    """The height of the land of the lab at (x, y), each from 0 to 9."""
    z = 62 + 1.15 * ((x - 4.5) ** 2 + (y - 4.5) ** 2)
    for w, a, b, s in HOLLOWS:
        z = z + w * np.exp(-((x - a) ** 2 + (y - b) ** 2) / s)
    return z


__all__ = ["AMMONIA", "BACK", "BAD", "BOHR", "Camera", "FORCE", "FULL", "GOOD", "HF", "HIGH", "HYBRID", "INK", "KJ", "LEFT", "LOW", "MAIN", "MARK",
           "MB", "MEASURED", "MIDDLE", "PASS", "RIGHT", "SHEET", "SHEET_PASSES", "SHEET_PEAK", "SLOPE", "STRUT", "VALLEYS", "VALLEY_COLOR", "WAVE",
           "ball", "bar", "bead", "box", "by_others", "card", "climb", "computed", "down", "end_of", "figure", "frame", "functools", "height",
           "hessian", "inside", "land", "lines", "math", "measured", "np", "num", "page", "patch", "pl", "roll", "rows", "sheet", "slope", "split",
           "table", "tint", "track", "umbrella", "uphill"]
