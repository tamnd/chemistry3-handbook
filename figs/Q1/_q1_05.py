"""Shared by the figures of Q1, Chapter 5: the functions of hydrogen, shapes of the angle in space, cuts through a cloud, and graphs.

A positive part of a function is blue with a full line, a negative part is orange with a dashed line, and a plus or a minus stands on it.
The square of a function is purple. Lengths are in pm in the graphs and in bohr in the functions. The numbers of the text are checked here
and in the programs with an `assert`: the shares and the averages by adding up small steps, as the notes of the chapter say.
"""

import math

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, WIDE
from chb.figlib import physics as pl

SMALL, INK, WALL, NIGHT = "footnotesize", "#1F2328", "#64748B", "#0B1020"
MOST = 4.8                                                        # inches, for a block of 0.9 of the text
A0 = 52.9177210544                                                # pm, CODATA 2022
HARTREE = 27.211386                                               # eV
RY = HARTREE / 2
HBAR2 = 0.0380998                                                 # hbar^2/(2 m_e) in eV nm^2
PULL = 1.439964                                                   # e^2/(4 pi eps0) in eV nm
MP, MD, MT = 1836.152673, 3670.482968, 5496.921536                # the nuclei in electron masses
RINF = 10973731.568                                               # 1/m
assert round(2000 * HBAR2 / PULL, 2) == round(A0, 2) and round(1e6 * HBAR2 / A0 ** 2, 3) == round(RY, 3) and round(1 / HBAR2, 2) == 26.25


# ------------------------------------------------------------------------------------------------ words and lines
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words, pos=pos, color=color, **kw)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def area(c, f, pts, color, k=0.85):
    """A filled piece of a graph, without an edge."""
    c.path([f(*p) for p in pts], closed=True, color=None, fill=tint(color, k), layer=FILL)


def under(c, f, g, a, b, color=SQUARE, k=0.8, n=160):
    """The area between the curve g and the axis, from a to b."""
    area(c, f, [(a, 0)] + [(x, g(x)) for x in np.linspace(a, b, n)] + [(b, 0)], color, k)


def wave(c, pts, base, width=1.7, fill=True, k=0.82):
    """A function as points of the drawing around the height `base`: blue and full above it, orange and dashed below it."""
    pts = [tuple(map(float, p)) for p in pts]
    runs, now = [], [pts[0]]
    for p, q in zip(pts, pts[1:]):
        a, b = p[1] - base, q[1] - base
        if a * b < 0:
            t = a / (a - b)
            m = (p[0] + t * (q[0] - p[0]), base)
            runs.append([*now, m])
            now = [m]
        now.append(q)
        if abs(b) < 1e-9:
            runs.append(now)
            now = [q]
    runs.append(now)
    for r in runs:
        if len(r) < 2:
            continue
        up = max(r, key=lambda p: abs(p[1] - base))[1] > base
        col = PLUS if up else MINUS
        if fill:
            c.path([(r[0][0], base), *r, (r[-1][0], base)], closed=True, color=None, fill=tint(col, k), layer=FILL)
        c.path(r, color=col, width=width, dash="solid" if up else "dashed")


def cross(c, x0, y0, x1, y1):
    """A wrong picture is crossed out, as in the other volumes."""
    c.segment((x0, y0), (x1, y1), color=KINETIC, width=2.2)
    c.segment((x0, y1), (x1, y0), color=KINETIC, width=2.2)


def electron(c, x, y, r=0.13, col=TOTAL):
    c.circle((x, y), r, n=40, color=col, fill="white", width=0.9)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=col, width=0.9)


def proton(c, x, y, r=0.16, words="+"):
    c.circle((x, y), r, n=40, color=None, fill=INK)
    if words:
        text(c, x, y, words, "white", gap=0)


def upright(c, f, ticks, words=r"\mathrm{energy}", unit=r"\mathrm{eV}", grid=True, over=0.3):
    """The axis of the energy at the left of a frame, with its ticks and with light lines across."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.path([f(x0, y0), f(x0, y1) + np.array([0, over])], color=INK, width=0.5, arrow="->", layer=BACK)
    for t in ticks:
        if grid:
            c.path([f(x0, t), f(x1, t)], color="light", width=0.4, layer=BACK)
        c.tick(f(x0, t), (1, 0))
        c.label(f(x0, t), f"{t:g}", pos="left", size=SMALL, gap=2.6, tick=True)
    c.label(f(x0, y1) + np.array([0, over]), words + (rf"\;({unit})" if unit else ""), pos="right", gap=4)


# ------------------------------------------------------------------------------------------------ the functions of hydrogen
RADIAL = {(1, 0): lambda x: 2 * np.exp(-x),
          (2, 0): lambda x: (1 - x / 2) * np.exp(-x / 2) / math.sqrt(2),
          (2, 1): lambda x: x * np.exp(-x / 2) / (2 * math.sqrt(6)),
          (3, 0): lambda x: 2 / (3 * math.sqrt(3)) * (1 - 2 * x / 3 + 2 * x * x / 27) * np.exp(-x / 3),
          (3, 1): lambda x: 8 / (27 * math.sqrt(6)) * (x - x * x / 6) * np.exp(-x / 3),
          (3, 2): lambda x: 4 / (81 * math.sqrt(30)) * x * x * np.exp(-x / 3)}
NAME = {(1, 0): "1s", (2, 0): "2s", (2, 1): "2p", (3, 0): "3s", (3, 1): "3p", (3, 2): "3d"}
SIX = tuple(RADIAL)


def shell(n, l, pm):
    """The radial distribution u^2 at a distance in pm, for one proton, in 1/pm."""
    x = np.asarray(pm, float) / A0
    return (x * RADIAL[n, l](x)) ** 2 / A0


def density(pm):
    """The density of 1s at a distance in pm, in 1/pm^3."""
    return np.exp(-2 * np.asarray(pm, float) / A0) / (math.pi * A0 ** 3)


def share(n, l, a, b, steps=20000):
    """The chance between the distances a and b in pm, by adding up small steps (the middle of each step)."""
    h = (b - a) / steps
    return float(np.sum(shell(n, l, a + h * (np.arange(steps) + 0.5))) * h)


def mean(n, l):
    h = 0.05
    r = h * (np.arange(80000) + 0.5)
    return float(np.sum(r * shell(n, l, r)) * h)


assert all(abs(share(n, l, 0, 4000, 80000) - 1) < 1e-6 for n, l in SIX)
assert [round(mean(*s) / A0, 3) for s in SIX] == [1.5, 6, 5, 13.5, 12.5, 10.5]
assert [round(mean(*s)) for s in SIX] == [79, 318, 265, 714, 661, 556]
assert [round(100 * share(*s, 0, 100), 1) for s in SIX[:5]] == [72.8, 5.3, 4.3, 1.4, 1.4] and round(100 * share(3, 2, 0, 100), 2) == 0.03
assert [round(100 * share(*s, 0, A0), 2) for s in SIX[:3]] == [32.33, 3.43, 0.37]
assert round(share(1, 0, 2 * A0, 3000), 3) == 0.238 and round(share(1, 0, 0, 140.8), 3) == 0.900


def hills(n, l):
    """The hills of the radial distribution in pm."""
    r = np.arange(0, 3000, 0.1)
    p = shell(n, l, r)
    return [float(r[i]) for i in range(1, len(r) - 1) if p[i] > p[i - 1] and p[i] >= p[i + 1]]


# the direction: x, y, z on a ball of radius 1 (the shapes without the factor in front)
FORM = {"s": lambda x, y, z: 1 + 0 * x, "pz": lambda x, y, z: z, "px": lambda x, y, z: x, "py": lambda x, y, z: y,
        "dz2": lambda x, y, z: 3 * z * z - 1, "dxz": lambda x, y, z: x * z, "dyz": lambda x, y, z: y * z, "dxy": lambda x, y, z: x * y,
        "dx2y2": lambda x, y, z: x * x - y * y, "dy2z2": lambda x, y, z: y * y - z * z, "dz2x2": lambda x, y, z: z * z - x * x,
        "ring": lambda x, y, z: np.sqrt(x * x + y * y)}
FRONT = {"s": 1 / 4, "pz": 3 / 4, "px": 3 / 4, "py": 3 / 4, "dz2": 5 / 16, "dxz": 15 / 4, "dyz": 15 / 4, "dxy": 15 / 4, "dx2y2": 15 / 16}
FRONT = {k: math.sqrt(v / math.pi) for k, v in FRONT.items()}
SIGN = {"s": "s", "pz": r"$\mathrm{p}_z$", "px": r"$\mathrm{p}_x$", "py": r"$\mathrm{p}_y$", "dz2": r"$\mathrm{d}_{z^2}$", "dxz": r"$\mathrm{d}_{xz}$",
        "dyz": r"$\mathrm{d}_{yz}$", "dxy": r"$\mathrm{d}_{xy}$", "dx2y2": r"$\mathrm{d}_{x^2-y^2}$"}


def on_ball(f, g):
    """The sum of f times g over the ball of radius 1."""
    t, p = np.meshgrid((np.arange(400) + 0.5) * math.pi / 400, (np.arange(400) + 0.5) * math.pi / 200)
    v = np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)
    return float(np.sum(f(*v) * g(*v) * np.sin(t)) * math.pi / 400 * math.pi / 200)


for _a in FRONT:
    for _b in FRONT:
        assert abs(FRONT[_a] * FRONT[_b] * on_ball(FORM[_a], FORM[_b]) - (_a == _b)) < 1e-4, (_a, _b)
assert [round(FRONT[k], 3) for k in ("s", "pz", "dz2", "dxz", "dx2y2")] == [0.282, 0.489, 0.315, 1.093, 0.546]


def psi(n, l, form, x, y, z):
    """The function of a state at places in bohr (arrays)."""
    r = np.sqrt(x * x + y * y + z * z) + 1e-9
    return RADIAL[n, l](r) * FRONT[form] * FORM[form](x / r, y / r, z / r)


# ------------------------------------------------------------------------------------------------ filled regions from a grid of numbers
def loops(grid, box):
    """The closed borders of the places where the grid of numbers is above zero. grid[j, i] is at (x_i, y_j) of the box."""
    g = np.pad(np.asarray(grid, float), 1, constant_values=-1e-6)
    ny, nx = g.shape
    hx, hy = (box[1] - box[0]) / (nx - 3), (box[3] - box[2]) / (ny - 3)
    up = g > 0
    code = up[:-1, :-1] * 1 + up[:-1, 1:] * 2 + up[1:, 1:] * 4 + up[1:, :-1] * 8
    nxt, start = {}, []

    def at(j, i, e):                                               # the crossing on an edge of the grid: ("h", j, i) or ("v", j, i)
        k = ("h", j, i) if e == 0 else ("v", j, i + 1) if e == 1 else ("h", j + 1, i) if e == 2 else ("v", j, i)
        return k

    turn = {1: [(3, 0)], 2: [(0, 1)], 3: [(3, 1)], 4: [(1, 2)], 6: [(0, 2)], 7: [(3, 2)], 8: [(2, 3)], 9: [(2, 0)], 11: [(2, 1)], 12: [(1, 3)],
            13: [(1, 0)], 14: [(0, 3)], 5: [(3, 0), (1, 2)], 10: [(0, 1), (2, 3)]}
    for j, i in zip(*np.nonzero((code > 0) & (code < 15))):
        j, i = int(j), int(i)
        for a, b in turn[int(code[j, i])]:
            nxt[at(j, i, b)] = at(j, i, a)
    def place(k):
        kind, j, i = k
        a, b = (g[j, i], g[j, i + 1]) if kind == "h" else (g[j, i], g[j + 1, i])
        t = min(0.98, max(0.02, a / (a - b)))
        x, y = (i + t, j) if kind == "h" else (i, j + t)
        return (box[0] + (x - 1) * hx, box[2] + (y - 1) * hy)
    out, seen = [], set()
    for k in nxt:
        if k in seen:
            continue
        run = []
        while k not in seen:
            seen.add(k)
            run.append(place(k))
            k = nxt[k]
        out.append(np.array(run))
    return [r for r in out if len(r) > 5]


def turned(p):
    x, y = p[:, 0], p[:, 1]
    return float(np.sum(x * np.roll(y, -1) - y * np.roll(x, -1)) / 2)


def holds(ring, q):
    x, y = ring[:, 0], ring[:, 1]
    x2, y2 = np.roll(x, -1), np.roll(y, -1)
    with np.errstate(divide="ignore", invalid="ignore"):
        hit = ((y > q[1]) != (y2 > q[1])) & (q[0] < (x2 - x) * (q[1] - y) / (y2 - y) + x)
    return bool(np.sum(hit) % 2)


def regions(grid, box, rounds=1, thin=0.0):
    """Polygons for the places where the grid is above zero. A hole is joined to the border around it by a cut, so that one path fills it."""
    rings = loops(grid, box)
    for _ in range(rounds):
        rings = [(np.roll(r, 1, 0) + 2 * r + np.roll(r, -1, 0)) / 4 for r in rings]
    if thin:
        rings = [slim(r, thin) for r in rings]
    if not rings:
        return []
    big = max(rings, key=lambda r: abs(turned(r)))
    s = 1 if turned(big) > 0 else -1
    outer = [r for r in rings if s * turned(r) > 0]
    mine = {i: [] for i in range(len(outer))}
    for h in (r for r in rings if s * turned(r) <= 0):
        homes = [i for i, o in enumerate(outer) if holds(o, h[0])]
        if homes:
            mine[min(homes, key=lambda i: abs(turned(outer[i])))].append(h)
    out = []
    for i, o in enumerate(outer):
        for h in sorted(mine[i], key=lambda r: -r[:, 0].max()):
            d = ((o[:, None, :] - h[None, :, :]) ** 2).sum(axis=2)
            a, b = np.unravel_index(np.argmin(d), d.shape)
            o = np.concatenate([o[:a + 1], h[b:], h[:b + 1], o[a:]])
        out.append(o)
    return out


def slim(p, eps):
    """Fewer points on a closed line: a point goes when it is nearer than eps to the line between its neighbours that stay."""
    def rdp(q):
        if len(q) < 3:
            return q
        a, b = q[0], q[-1]
        d = b - a
        n = np.hypot(*d)
        e = np.abs(d[0] * (q[:, 1] - a[1]) - d[1] * (q[:, 0] - a[0])) / n if n > 1e-12 else np.hypot(*(q - a).T)
        k = int(np.argmax(e))
        if e[k] <= eps:
            return np.array([a, b])
        return np.concatenate([rdp(q[:k + 1])[:-1], rdp(q[k:])])
    k = int(np.argmax(((p - p[0]) ** 2).sum(axis=1)))
    return np.concatenate([rdp(p[:k + 1])[:-1], rdp(np.concatenate([p[k:], p[:1]]))[:-1]])


# ------------------------------------------------------------------------------------------------ a shape of the angle in space
VIEW = (25, 18)                                                   # the eye: degrees around z from x, and above the plane


def eye(view=VIEW):
    """The three directions of a view: right and up on the page, and toward the eye."""
    a, e = math.radians(view[0]), math.radians(view[1])
    n = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    r = np.array([-math.sin(a), math.cos(a), 0.0])
    return r, np.cross(n, r), n


def spot(p, at, scale, view=VIEW):
    r, u, _ = eye(view)
    p = np.asarray(p, float)
    return at[0] + scale * float(p @ r), at[1] + scale * float(p @ u)


BANDS = ((0.0, 0.16), (0.30, 0.30), (0.46, 0.42), (0.60, 0.54), (0.74, 0.66), (0.88, 0.78))


_H, _D = 0.62, 0.36                                               # where the signs stand: a part of the length of a leaf
LEAVES = {"s": (((0.1, 0, 0), 1),), "pz": (((0, 0, _H), 1), ((0, 0, -_H), -1)), "px": (((_H, 0, 0), 1), ((-_H, 0, 0), -1)),
          "py": (((0, _H, 0), 1), ((0, -_H, 0), -1)), "dz2": (((0, 0, 1.3), 1), ((0, 0, -1.3), 1), ((0.35, -0.75, 0), -1)),
          "dxz": tuple(((a * _D * 0.62, 0, b * _D * 0.62), a * b) for a in (1, -1) for b in (1, -1)),
          "dyz": tuple(((0, a * _D * 0.62, b * _D * 0.62), a * b) for a in (1, -1) for b in (1, -1)),
          "dxy": tuple(((a * _D * 0.62, b * _D * 0.62, 0), a * b) for a in (1, -1) for b in (1, -1)),
          "dx2y2": (((_H, 0, 0), 1), ((-_H, 0, 0), 1), ((0, _H, 0), -1), ((0, -_H, 0), -1)),
          "dy2z2": (((0, _H, 0), 1), ((0, -_H, 0), 1), ((0, 0, _H), -1), ((0, 0, -_H), -1)),
          "dz2x2": (((0, 0, _H), 1), ((0, 0, -_H), 1), ((_H, 0, 0), -1), ((-_H, 0, 0), -1))}


def shape(c, at, scale, form, view=VIEW, n=150, reach=None, square=False, bands=BANDS, marks=True):
    """The surface whose distance from the centre is the size of the function in each direction, lighted from the upper left.
    Gives back a function that tells whether a point in space is hidden by the surface."""
    f = FORM[form]
    r, u, e = eye(view)
    probe = np.random.default_rng(1).normal(size=(4000, 3))
    probe /= np.linalg.norm(probe, axis=1)[:, None]
    top = float(np.max(np.abs(f(*probe.T)))) * 1.02
    reach = reach or 1.06 * top
    s = np.linspace(-reach, reach, n)
    px, py = np.meshgrid(s, s)
    base = px[..., None] * r + py[..., None] * u

    def gap(p):
        """Below zero inside of the surface."""
        d = np.sqrt((p * p).sum(axis=-1)) + 1e-12
        v = f(*np.moveaxis(p / d[..., None], -1, 0))
        return d - (v * v if square else np.abs(v))

    ts = np.linspace(reach, -reach, 170)
    low = np.full(px.shape, np.inf)
    first = np.full(px.shape, np.nan)
    before = np.full(px.shape, np.inf)
    for t in ts:
        g = gap(base + t * e)
        new = np.isnan(first) & (g < 0)
        step = ts[0] - ts[1]
        with np.errstate(invalid="ignore", divide="ignore"):
            first = np.where(new, t + step * np.where(np.isfinite(before), -g / (before - g), 0), first)
        low, before = np.minimum(low, g), g
    inside = np.isfinite(first)
    p = base + np.where(inside, first, 0.0)[..., None] * e
    h = 1e-3 * reach
    normal = np.stack([gap(p + h * k) - gap(p - h * k) for k in np.eye(3)], axis=-1)
    normal /= np.linalg.norm(normal, axis=-1)[..., None] + 1e-12
    lamp = -0.45 * r + 0.62 * u + 0.64 * e
    light = np.clip(normal @ (lamp / np.linalg.norm(lamp)), 0, 1)
    d = np.linalg.norm(p, axis=-1)[..., None] + 1e-12
    sign = np.sign(f(*np.moveaxis(p / d, -1, 0)))
    for up, col in ((1, SQUARE if form == "ring" else PLUS), (-1, MINUS)):
        here = inside & (sign == up)
        if not here.any():
            continue
        lit = spread(np.where(here, light, np.nan), 3)
        edge = np.where(here, 1.0, -1.0)
        edge = np.where(~inside, np.maximum(-1.0, -low / reach * n / 3), edge)
        for level, k in bands:
            field = edge if level == 0 else np.minimum(edge, np.where(np.isnan(lit), -1, (lit - level) * 6))
            for q in regions(field, (-reach, reach, -reach, reach), rounds=2, thin=0.0015 * reach):
                c.path(np.asarray(at) + scale * q, closed=True, color=None, fill=tint(col, k), layer=FILL)
        for q in regions(edge, (-reach, reach, -reach, reach), rounds=2, thin=0.0015 * reach):
            c.path(np.asarray(at) + scale * q, closed=True, color=col, width=0.6)

    for q, up in LEAVES.get(form, ()):
        i, j = (round(float((np.asarray(q) @ w + reach) / (2 * reach) * (n - 1))) for w in (r, u))
        if marks and inside[j, i] and sign[j, i] == up:
            m = spot(q, at, scale, view)
            c.circle(m, 0.17, n=30, color=None, fill="white")
            mark(c, *m, up > 0, size=0.1, col=PLUS if up > 0 else MINUS, width=1.2)

    def hidden(q):
        q = np.asarray(q, float)
        i, j = (round(float((q @ w + reach) / (2 * reach) * (n - 1))) for w in (r, u))
        return 0 <= i < n and 0 <= j < n and bool(inside[j, i]) and first[j, i] > q @ e + 0.01 * reach

    return hidden


def spread(a, steps):
    """The numbers of a grid carried over its border into the empty places."""
    for _ in range(steps):
        b = np.pad(a, 1, constant_values=np.nan)
        near = np.stack([b[:-2, 1:-1], b[2:, 1:-1], b[1:-1, :-2], b[1:-1, 2:]])
        have = ~np.isnan(near)
        total, count = np.where(have, near, 0).sum(axis=0), have.sum(axis=0)
        a = np.where(np.isnan(a) & (count > 0), total / np.maximum(count, 1), a)
    return a


def axes3(c, at, scale, length, view=VIEW, hidden=None, names=("x", "y", "z"), width=0.7, words=True, color=INK, longer=1.0, back=0.86):
    """The three axes through the centre; what the surface hides is not drawn. The arrows go to the plus side."""
    for k, name in enumerate(names):
        if not name:
            continue
        d = np.eye(3)[k]
        far = length * (longer if name == "x" else 1)
        for a, b in ((-back * length, 0.0), (0.0, far)):
            run, runs = [], []
            for t in np.linspace(a, b, 80):
                if hidden and hidden(t * d):
                    if len(run) > 1:
                        runs.append(run)
                    run = []
                else:
                    run.append(spot(t * d, at, scale, view))
            if len(run) > 1:
                runs.append(run)
            for q in runs:
                last = b > 0 and q is runs[-1] and q is run
                if last:
                    c.arrow(q[0], q[-1], color=color, width=width)
                else:
                    c.segment(q[0], q[-1], color=color, width=width)
        if words:
            x, y = spot((far + 0.16 * length * (1.5 if name == "x" else 1)) * d, at, scale, view)
            c.label((x, y), name, pos="center", gap=0, size=SMALL)


def mark(c, x, y, up, size=0.13, col="white", width=1.3):
    """A plus or a minus as two strokes, on a leaf."""
    c.segment((x - size, y), (x + size, y), color=col, width=width)
    if up:
        c.segment((x, y - size), (x, y + size), color=col, width=width)


# ------------------------------------------------------------------------------------------------ a cut through a cloud
STEPS = (0.02, 0.05, 0.11, 0.22, 0.4, 0.65)
TINTS = (0.86, 0.72, 0.56, 0.40, 0.22, 0.0)


def cut(c, at, scale, f, half, n=181, steps=STEPS, node=True, top=None, colours=(PLUS, MINUS), frame_it=True, up=None):
    """A cut through a function: f gets the places across and up as arrays. Strong colour is a large value. `scale` is cm for one unit."""
    up = up or half
    xs, ys = np.meshgrid(np.linspace(-half, half, n), np.linspace(-up, up, round(n * up / half)))
    v = f(xs, ys)
    top = top or float(np.max(np.abs(v)))
    box = (-half, half, -up, up)
    for s, col in zip((1, -1), colours):
        for level, k in zip(steps, TINTS):
            for q in regions(s * v / top / level - 1, box, rounds=1, thin=0.0016 * half):
                c.path(np.asarray(at) + scale * q, closed=True, color=None, fill=tint(col, k), layer=FILL)
    if frame_it:
        c.path([(at[0] + a * scale * half, at[1] + b * scale * up) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, color=GREY, width=0.6)
    return top


# ------------------------------------------------------------------------------------------------ the lines
def wavelength(n, low=2, mass=MP):
    """A line of hydrogen in empty space in nm, with the mass of the nucleus."""
    return 1e9 * (1 + 1 / mass) / (RINF * (1 / low ** 2 - 1 / n ** 2))


SEEN = {3: 656.4632, 4: 486.2691, 5: 434.1691, 6: 410.2899}      # NIST, data/Q1/hydrogen-lines/extract/balmer.csv
HEAVY = {3: 656.2824, 4: 486.1358, 5: 434.0501, 6: 410.1775}
assert [round(wavelength(n), 3) for n in SEEN] == [656.470, 486.274, 434.173, 410.294]
assert [round(wavelength(n, mass=MD), 3) for n in (3,)] == [656.291]
LIGHT = {3: "#D81E1E", 4: "#1C9CA8", 5: "#4338CA", 6: "#6D28D9"}  # near to what the eye sees, dark enough for white paper


__all__ = ["A0", "BACK", "FILL", "FORM", "FRONT", "FULL", "GREY", "HARTREE", "HBAR2", "HEAVY", "INK", "KINETIC", "LIGHT", "MD", "MINUS", "MOST", "MP", "MT",
           "NAME", "NIGHT", "PLUS", "POTENTIAL", "PULL", "RADIAL", "RINF", "RY", "SEEN", "SIGN", "SIX", "SMALL", "SQUARE", "TOTAL", "VIEW", "WALL", "WIDE",
           "area", "axes3", "cross", "cut", "density", "electron", "eye", "frame", "hills", "loops", "mark", "math", "mean", "np", "page", "pl", "proton", "psi",
           "regions", "shape", "share", "shell", "spot", "text", "tint", "under", "upright", "wave", "wavelength"]
