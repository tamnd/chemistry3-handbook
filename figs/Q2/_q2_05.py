"""Shared by the figures of Q2, Chapter 5: the walk to a pass and the way down on the test surface, small lands in space, molecules with arrows,
and the tables of data/Q2/ammonia-turn and data/Q2/ring-flip.

The rules are those of examples/Q2/pass. The surface itself is the one of Chapter 4 (_q2_04.py).
"""

import functools

from _q2_04 import (AMMONIA, BACK, BAD, BOHR, DATA, FORCE, FULL, GOOD, HF, HYBRID, INK, KJ, LEFT, MB, MEASURED, MIDDLE, RIGHT, SLOPE, STRUT, WAVE, Camera, ball, bar,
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


def ammonia(name):
    """A table of data/Q2/ammonia-turn."""
    return rows("Q2", "ammonia-turn", "extract", name + ".csv")


def ring(name):
    """A table of data/Q2/ring-flip."""
    return rows("Q2", "ring-flip", "extract", name + ".csv")


def atoms(folder, name):
    """The symbols and the places in pm of a stored shape."""
    with open(DATA / "Q2" / folder / "extract" / f"{name}.xyz", encoding="utf-8") as f:
        body = [line.split() for line in f.read().splitlines()[2:]]
    return [r[0] for r in body], 100 * np.array([[float(v) for v in r[1:4]] for r in body])


def waves_of(table, column, name):
    return [float(r["wavenumber"]) for r in table("waves") if r[column] == name]


@functools.lru_cache(maxsize=None)
def umbrella_curve(method):
    """The curve of ammonia by one method: heights in pm and energies in kJ/mol over the valley (the computed points), a smooth function through them,
    the height of the valley and the barrier. The function is a sum of even powers, so both sides are the same."""
    r = [q for q in ammonia("curve") if q["method"] == method]
    h, e, d = (np.array([float(q[k]) for q in r]) for k in ("height_pm", "energy_Eh", "bond_pm"))
    u, y = (h / 50) ** 2, (e - e[0]) * KJ
    n = min(6, len(h) - 1)
    a = np.polyfit(u, y, n)
    assert np.abs(np.polyval(a, u) - y).max() < 0.1, np.abs(np.polyval(a, u) - y).max()
    fine = np.linspace(0, 70, 7001)
    v = np.polyval(a, (fine / 50) ** 2)
    low = v.min()
    return h, y - low, (lambda x: np.polyval(a, (np.asarray(x, float) / 50) ** 2) - low), float(fine[v.argmin()]), float(-low), np.polyfit(u, d, n)


def umbrella_levels(method, heavy=1.00782503, most=4):
    """The lowest levels in 1/cm of the motion along the curve, with the bottom of the valley as zero. One coordinate only: the length of the way,
    in which every atom counts with its mass. All other motions are left out."""
    _, _, f, _, _, bond = umbrella_curve(method)
    h = np.linspace(-70, 70, 2801)
    d = np.polyval(bond, (h / 50) ** 2)
    out = np.sqrt(d ** 2 - h ** 2)
    mass = 3 * heavy * 14.003074 / (3 * heavy + 14.003074) + 3 * heavy * np.gradient(out, h) ** 2
    way = np.concatenate([[0], np.cumsum(np.sqrt((mass[1:] + mass[:-1]) / 2) * np.diff(h))]) / BOHR       # bohr times the root of a mass in u
    way -= way[-1] / 2
    s = np.linspace(way[0], way[-1], 1201)
    v = f(np.interp(s, way, h)) / KJ
    k = 1 / (2 * 1822.888486 * (s[1] - s[0]) ** 2)
    m = np.diag(2 * k + v) - np.diag(np.full(1200, k), 1) - np.diag(np.full(1200, k), -1)
    return np.linalg.eigvalsh(m)[:most] * 219474.63


def arrow_rows(place, wave):
    """The arrows of one motion: a row for each atom, and the longest arrow is 1 long."""
    return [[float(r[k]) for k in "xyz"] for r in ammonia("arrows") if r["place"] == place and int(r["wave"]) == wave]


def motion(c, spots, vectors, scale, color=BAD, r=0.3, width=2.0):
    """Arrows of one motion at the places of the atoms on the page."""
    for p, v, r in zip(spots, vectors, r if hasattr(r, "__len__") else [r] * len(spots), strict=True):
        q = scale * np.asarray(v, float)
        n = np.linalg.norm(q)
        if n > 0.06:
            c.arrow(p + r * q / n, p + r * q / n + q, color=color, width=width)


RING = {"chair": LEFT, "half-chair": PASS, "twist": GOOD, "boat": "#B45309"}


def ring_heights():
    """The energies of the four shapes over the chair in kJ/mol: B3LYP-D4/def2-TZVP at the shapes of B3LYP-D4/def2-SVP."""
    e = {r["shape"]: float(r["energy_large_set_Eh"]) for r in ring("shapes")}
    return {k: (v - e["chair"]) * KJ for k, v in e.items()}


def pucker(xyz):
    """The numbers of Cremer and Pople for a ring of six: how far it is from flat (in the unit of the places), and two angles in degrees.
    The first angle is 0 or 180 for a chair and 90 for a boat or a twist. The second one is a multiple of 60 for a boat and lies halfway for a twist."""
    r = np.asarray(xyz, float)[:6]
    r = r - r.mean(axis=0)
    a = 2 * np.pi * np.arange(6) / 6
    n = np.cross((r * np.sin(a)[:, None]).sum(axis=0), (r * np.cos(a)[:, None]).sum(axis=0))
    z = r @ (n / np.linalg.norm(n))
    x, y = np.sqrt(1 / 3) * (z * np.cos(2 * a)).sum(), -np.sqrt(1 / 3) * (z * np.sin(2 * a)).sum()
    q = np.sqrt(1 / 6) * (z * np.array([1, -1, 1, -1, 1, -1])).sum()
    return float(np.sqrt((z ** 2).sum())), math.degrees(math.atan2(math.hypot(x, y), q)), math.degrees(math.atan2(y, x)) % 360


def ring_place(xyz, turn=0.0, tilt=18.0, flip=1, axes=None):
    """The ring laid down: its mean plane is horizontal, then a turn about the upright axis and a look from a little above. Three numbers for each atom,
    to the right, up on the page and toward the eye. `flip` = -1 gives the mirror image."""
    r = np.asarray(xyz, float)
    r = r - r[:6].mean(axis=0)
    if axes is None:
        _, _, axes = np.linalg.svd(r[:6])
        if np.linalg.det(axes) < 0:
            axes[2] = -axes[2]
    r = r @ axes.T
    r[:, 2] *= flip
    a, b = math.radians(turn), math.radians(tilt)
    x, y = r[:, 0] * math.cos(a) - r[:, 1] * math.sin(a), r[:, 0] * math.sin(a) + r[:, 1] * math.cos(a)
    z = r[:, 2]
    return np.stack([x, z * math.cos(b) + y * math.sin(b), z * math.sin(b) - y * math.cos(b)], axis=1), axes


def laid_on(xyz, to):
    """The shape turned until its ring lies on the ring of `to`, and how far the six atoms are apart on average, in pm."""
    a, b = np.asarray(xyz, float), np.asarray(to, float)
    a, b = a - a[:6].mean(axis=0), b - b[:6].mean(axis=0)
    u, _, v = np.linalg.svd(a[:6].T @ b[:6])
    turn = u @ np.diag([1, 1, np.sign(np.linalg.det(u @ v))]) @ v
    a = a @ turn
    return a, float(np.sqrt(((a[:6] - b[:6]) ** 2).sum(axis=1).mean()))


def renamed(xyz, first, back):
    """The same ring, counted from another atom and, with `back`, the other way round. The hydrogen atoms stay behind their carbon atoms."""
    x = np.asarray(xyz, float)
    order = [(first + (-i if back else i)) % 6 for i in range(6)]
    home = [int(np.argmin(np.linalg.norm(x[:6] - q, axis=1))) for q in x[6:]]
    return x[order + [6 + j for i in order for j, h in enumerate(home) if h == i]]


def nearest(xyz, to, mirror=False):
    """The way to count the atoms of a ring that brings it nearest to `to`, laid on it. With `mirror` the mirror image is taken."""
    x = np.asarray(xyz, float) * (np.array([1, 1, -1]) if mirror else 1)
    return min((laid_on(renamed(x, i, b), to) for i in range(6) for b in (False, True)), key=lambda w: w[1])


def way_down():
    """The stored way down from the half-chair, with the side of the chair first: length, energy in kJ/mol over the chair, the ring in pm."""
    low = next(float(r["energy_small_set_Eh"]) for r in ring("shapes") if r["shape"] == "chair")
    out = [(float(r["gone"]), (float(r["energy_Eh"]) - low) * KJ, 100 * np.array([[float(r[a + str(i)]) for a in "xyz"] for i in range(1, 7)])) for r in ring("way")]
    if out[0][1] > out[-1][1]:
        out = [(-a, b, x) for a, b, x in reversed(out)]
    return out


def ring_draw(c, at, xyz, scale=0.0085, turn=0.0, tilt=18.0, flip=1, h=True, rc=0.15, rh=0.085, color="#334155", arrows=None, k=0.6, pale=False, axes=None):
    """A ring of six carbon atoms, drawn as sticks and small balls. The hydrogen atoms are thin and light. Gives the places of the atoms on the page."""
    q, axes = ring_place(xyz, turn, tilt, flip, axes)
    p = np.asarray(at, float) + scale * q[:, :2]
    n = len(p)
    bonds = [(i, (i + 1) % 6) for i in range(6)]
    if h and n > 6:
        bonds += [(int(np.argmin(np.linalg.norm(q[:6] - q[i], axis=1))), i) for i in range(6, n)]
    deep = (q[:6, 2].min(), q[:6, 2].max())
    for i, j in sorted(bonds, key=lambda b: q[b[0], 2] + q[b[1], 2]):
        near = ((q[i, 2] + q[j, 2]) / 2 - deep[0]) / (deep[1] - deep[0])
        if j < 6:
            c.segment(p[i], p[j], color=tint(color, 0.5 * (1 - min(1, max(0, near))) + (0.35 if pale else 0)), width=4.4)
        else:
            c.segment(p[i], p[j], color="#94A3B8", width=1.1)
            c.circle(p[j], rh, color="#94A3B8", fill="white", width=0.7)
    if arrows is not None:
        v = np.asarray(arrows, float) @ axes.T
        a, b = math.radians(turn), math.radians(tilt)
        vx, vy, vz = v[:, 0] * math.cos(a) - v[:, 1] * math.sin(a), v[:, 0] * math.sin(a) + v[:, 1] * math.cos(a), flip * v[:, 2]
        for i in range(6):
            u = k * np.array([vx[i], vz[i] * math.cos(b) + vy[i] * math.sin(b)])
            if np.linalg.norm(u) > 0.1:
                c.arrow(p[i], p[i] + u, color=BAD, width=1.7)
    return p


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
           "MB", "MEASURED", "MIDDLE", "PASS", "RIGHT", "RING", "SHEET", "SHEET_PASSES", "SHEET_PEAK", "SLOPE", "STRUT", "VALLEYS", "VALLEY_COLOR",
           "WAVE", "ammonia", "arrow_rows", "atoms", "ball", "bar", "bead", "box", "by_others", "card", "climb", "computed", "down", "end_of",
           "figure", "frame", "functools", "height", "hessian", "inside", "laid_on", "land", "lines", "math", "measured", "motion", "nearest", "np", "num", "page",
           "patch", "pl", "pucker", "ring", "ring_draw", "ring_heights", "ring_place", "roll", "rows", "sheet", "slope", "split", "table", "tint",
           "track", "umbrella", "umbrella_curve", "umbrella_levels", "uphill", "waves_of", "way_down"]
