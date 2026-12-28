"""Shared by the figures of Q2, Chapter 11: the charges, dipole moments, levels, clouds and walls of data/Q2/charges-3, the measured
values of the text, and the things that come back on its pages: lines of equal density, a wall with colours, an orbital in space.

All numbers of the chapter are computed here or in the figure, and an `assert` compares them with the text.
"""

from functools import lru_cache

from _q2_09 import (
    BACK,
    FIELD,
    FILL,
    FULL,
    GRADIENT,
    GREY,
    HF,
    HYBRID,
    MARK,
    MEASURED,
    SMALL,
    WARN,
    arrow,
    bonds_of,
    card,
    computed,
    cos,
    dist,
    elements,
    exp,
    graph,
    grid_table,
    hypot,
    log10,
    measured,
    models,
    np,
    page,
    pi,
    radians,
    rect,
    rows,
    sin,
    sqrt,
    table,
    through,
    tint,
    words,
)
from chb.figlib import physics as pl

SETS = ("sto-3g", "6-31g*", "def2-tzvp", "aug-cc-pvtz")
SET_NAME = {"sto-3g": "STO-3G", "6-31g*": "6-31G*", "def2-tzvp": "def2-TZVP", "aug-cc-pvtz": "aug-cc-pVTZ"}
MAIN = "6-31g*"                                                                          # def2-tzvp, when these runs have ended
RULES = ("Mulliken", "Loewdin", "intrinsic", "Hirshfeld", "field")
RULE_NAME = {"Mulliken": "Mulliken", "Loewdin": "Löwdin", "intrinsic": "intrinsic", "Hirshfeld": "Hirshfeld", "field": "field"}
RULE_HUE = {"Mulliken": "#BE123C", "Loewdin": "#86198F", "intrinsic": "#1D4ED8", "Hirshfeld": "#0D9488", "field": "#B45309"}
PLUS, MINUS = "#1D4ED8", "#B45309"                                                       # the two signs of an orbital
LOW, HIGH = "#BE123C", "#1D4ED8"                                                         # a low and a high potential
MU = {"carbon-monoxide": 0.112, "water": 1.857, "ammonia": 1.476, "formaldehyde": 2.332, "methanol": 1.672, "dimethyl-ether": 1.302,
      "acetone": 2.880, "propane": 0.084}                                                # D, measured, cccbdbdipoles2022
FORMULA = {"hydrogen": "H_2", "nitrogen": "N_2", "carbon-monoxide": "CO", "carbon-dioxide": "CO_2", "water": "H_2O", "ammonia": "NH_3",
           "methane": "CH_4", "ethyne": "C_2H_2", "ethene": "C_2H_4", "formaldehyde": "CH_2O"}
FLAT = ((0, 1, 0), (0, 0, -1), (-1, 0, 0))                                              # water in the plane of the page, hydrogen below
DEBYE = 4.80320                                                                          # D for one e over one angstrom


# ---------------------------------------------------------------------------------------------- the tables
@lru_cache
def our(name):
    return rows(f"Q2/charges-3/extract/{name}.csv")


def _of(name, structure, basis):
    out = [r for r in our(name) if r["structure"] == structure and r["set"] == basis]
    assert out, (name, structure, basis)
    return out


def atoms(structure):
    """The computed places, B3LYP/6-31G*, in angstroms."""
    return [(r["symbol"], tuple(float(r[k]) / 100 for k in ("x_pm", "y_pm", "z_pm"))) for r in our("places") if r["structure"] == structure]


def charges(structure, rule, basis=MAIN):
    """The charges of a rule in the order of the atoms."""
    return [float(r[rule]) for r in _of("charges", structure, basis)]


def oxygen(structure, rule, basis=MAIN):
    """The charge of the oxygen atom; for ammonia the one of nitrogen."""
    heavy = "N" if structure == "ammonia" else "O"
    return next(q for q, (s, _) in zip(charges(structure, rule, basis), atoms(structure)) if s == heavy)


def dipole(structure, basis=MAIN):
    """The dipole moment of the cloud in D."""
    r, = _of("dipoles", structure, basis)
    return sqrt(sum(float(r[k]) ** 2 for k in ("x_D", "y_D", "z_D")))


def functions(structure, basis):
    return int(_of("dipoles", structure, basis)[0]["functions"])


def dipole_of(structure, rule, basis=MAIN):
    """The dipole moment that the charges make at the places of the nuclei, in D."""
    p = np.array([q for _, q in atoms(structure)])
    return float(DEBYE * np.linalg.norm(np.array(charges(structure, rule, basis)) @ p))


def levels(structure, method):
    """The highest filled and the lowest empty level in eV."""
    r = [x for x in our("levels") if (x["structure"], x["method"]) == (structure, method)]
    return max(float(x["energy_eV"]) for x in r if x["filled"] == "1"), min(float(x["energy_eV"]) for x in r if x["filled"] == "0")


def halves(basis, method="B3LYP"):
    """Water as computed by others: the dipole moment in D, and the charge of oxygen by halves."""
    r, = (x for x in rows("Q2/levels-and-charges/extract/water.csv") if (x["method"], x["set"]) == (method, basis))
    return float(r["dipole_D"]), float(r["charge_by_halves"])


def price():
    """For ten molecules, as computed by others: minus the highest level by HF and by B3LYP, the measured price in eV, and its kind."""
    return {r["structure"]: (-float(r["level_HF_eV"]), -float(r["level_B3LYP_eV"]), float(r["measured_price_eV"]), r["kind"])
            for r in rows("Q2/levels-and-charges/extract/levels.csv")}


def triangle(c, p, color=HYBRID, r=0.13):
    """Computed by others."""
    c.path([(p[0], p[1] + r), (p[0] - 0.87 * r, p[1] - 0.5 * r), (p[0] + 0.87 * r, p[1] - 0.5 * r)], closed=True, color=color, width=1.1, fill="white", layer=MARK)


@lru_cache
def free_atom(symbol):
    r = [x for x in our("free-atoms") if x["symbol"] == symbol]
    return np.array([float(x["r_pm"]) / 100 for x in r]), np.log(np.array([float(x["density_au"]) for x in r]) + 1e-12)


def free(symbol, r):
    """The density of a round free atom at the distance r in angstroms, in atomic units."""
    a, b = free_atom(symbol)
    return np.exp(np.interp(r, a, b))


def round_atoms(structure, points):
    """For each atom the density of the round free atom at the points (angstroms)."""
    points = np.asarray(points, float)
    return np.array([free(s, np.linalg.norm(points - np.array(p), axis=-1)) for s, p in atoms(structure)])


def bond():
    """The line through carbon and oxygen of methanol: place in pm from carbon, and the density."""
    r = our("bond")
    return np.array([float(x["x_pm"]) for x in r]), np.array([float(x["density_au"]) for x in r])


@lru_cache
def plane(height=0):
    """The density of methanol in a plane at this height in pm over the heavy atoms: x, y in angstroms and the table [y][x]."""
    r = [x for x in our("plane") if float(x["height_pm"]) == height]
    x, y = sorted({float(q["x_pm"]) for q in r}), sorted({float(q["y_pm"]) for q in r})
    assert len(r) == len(x) * len(y)
    return np.array(x) / 100, np.array(y) / 100, np.array([float(q["density_au"]) for q in r]).reshape(len(y), len(x))


# ---------------------------------------------------------------------------------------------- lines of equal value
def finer(x, y, f, k=4):
    """The same table with k times as many lines, by cubic steps between the points."""
    def along(t, g):
        n, s = len(t), np.arange((len(t) - 1) * k + 1) / k
        i = np.minimum(s.astype(int), n - 2)
        u = s - i
        p = [g[np.clip(i + j, 0, n - 1)] for j in (-1, 0, 1, 2)]
        u = u.reshape(-1, *[1] * (g.ndim - 1))
        new = 0.5 * (2 * p[1] + (p[2] - p[0]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u ** 2 + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * u ** 3)
        return t[0] + (t[-1] - t[0]) * s / (n - 1), new
    x2, g = along(np.asarray(x), np.asarray(f).T)
    y2, g = along(np.asarray(y), g.T)
    return x2, y2, g


def rings(x, y, f, level):
    """The lines f = level of a table f[y][x], by marching squares, joined."""
    g = np.asarray(f, float) - level
    g = np.where(g == 0, 1e-12, g)
    up = g >= 0
    s = up[:-1, :-1].astype(int) + up[:-1, 1:] + up[1:, 1:] + up[1:, :-1]
    segs = []
    for j, i in zip(*np.nonzero((s > 0) & (s < 4))):
        v = (g[j, i], g[j, i + 1], g[j + 1, i + 1], g[j + 1, i])
        p = ((x[i], y[j]), (x[i + 1], y[j]), (x[i + 1], y[j + 1]), (x[i], y[j + 1]))
        e = []
        for a in range(4):
            b = (a + 1) % 4
            if (v[a] < 0) != (v[b] < 0):
                t = v[a] / (v[a] - v[b])
                e.append((p[a][0] + t * (p[b][0] - p[a][0]), p[a][1] + t * (p[b][1] - p[a][1])))
        pairs = [(e[0], e[1])] if len(e) == 2 else [(e[0], e[1]), (e[2], e[3])] if (sum(v) < 0) == (v[0] < 0) else [(e[0], e[3]), (e[1], e[2])]
        segs += [q for q in pairs if hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]) > 1e-9]
    return [np.asarray(q) for q in pl._join(segs)]


def thin(line, step=0.02):
    """Fewer points: a point goes when it is nearer than step to the line between its neighbours that stay."""
    if len(line) < 5:
        return line
    keep, last = [0], 0
    for i in range(1, len(line) - 1):
        a, b = line[last], line[i + 1]
        d = b - a
        n = hypot(*d)
        part = line[last + 1:i + 1] - a
        off = np.abs(part[:, 0] * d[1] - part[:, 1] * d[0]) / n if n > 1e-9 else np.hypot(part[:, 0], part[:, 1])
        if off.max() > step:
            keep.append(i)
            last = i
    return line[[*keep, len(line) - 1]]


def spots(c, x, y, f, color, at=(0.0, 0.0), scale=1.0, back="white", edge=None, width=0.6, layer=None, step=0.006):
    """Fills the places with f > 0. A hole gets the colour `back`."""
    kw = {} if layer is None else {"layer": layer}
    x2, y2 = np.r_[2 * x[0] - x[1], x, 2 * x[-1] - x[-2]], np.r_[2 * y[0] - y[1], y, 2 * y[-1] - y[-2]]
    g = np.pad(np.asarray(f, float), 1, constant_values=-1e-6)
    found = []
    for r in rings(x2, y2, g, 0.0):
        if len(r) < 6:
            continue
        a, b = r, np.roll(r, -1, axis=0)
        area = float((a[:, 0] * b[:, 1] - b[:, 0] * a[:, 1]).sum() / 2)
        k = int(np.argmax(np.hypot(*(b - a)[:-1].T)))
        d = r[k + 1] - r[k]
        n = np.array([-d[1], d[0]]) / (hypot(*d) + 1e-12) * (1 if area > 0 else -1)
        q = (r[k] + r[k + 1]) / 2 + 0.3 * (x[1] - x[0]) * n
        i, j = int(np.clip(round((q[0] - x2[0]) / (x2[1] - x2[0])), 0, len(x2) - 1)), int(np.clip(round((q[1] - y2[0]) / (y2[1] - y2[0])), 0, len(y2) - 1))
        found.append((abs(area), g[j, i] > 0, r))
    for _, full, r in sorted(found, key=lambda t: -t[0]):
        c.path([(at[0] + scale * u, at[1] + scale * v) for u, v in thin(r, step)], closed=True, color=edge, fill=color if full else back, width=width, **kw)


@lru_cache
def water_density():
    """The density of water in the plane of its atoms, from the five filled orbitals of Hartree-Fock/STO-3G. x is the direction from hydrogen to
    hydrogen, y points away from the hydrogen side, both in angstroms from oxygen; the table is [y][x]."""
    x, y = np.arange(-26, 27) / 10, np.arange(-27, 24) / 10
    u, v = np.meshgrid(x, y)
    return x, y, density_of_water(np.stack([0 * u, u, -v], axis=-1))


def density_of_water(points):
    """The same density at points in space (angstroms, the axes of places.csv), in atomic units."""
    return sum(2 * value(orbital("levels", i), points) ** 2 for i in range(1, 6))


def in_plane(place):
    """A place of the molecule in the plane of water_density."""
    return place[1], -place[2]


def cloud(c, at, scale, window=(-2.3, 2.3, -2.5, 2.0), top=0, low=-10, color=HYBRID, k=(0.93, 0.35), lines=True, table=None):
    """A density in a plane, the one of water if no table (x, y, f[y][x]) is given: each line is half of the one before. The box starts at `at`, the
    lower left corner."""
    x, y, f = table or water_density()
    x, y, g = finer(x, y, np.log2(f))
    a, b = (x >= window[0] - 1e-9) & (x <= window[1] + 1e-9), (y >= window[2] - 1e-9) & (y <= window[3] + 1e-9)
    x, y, g = x[a], y[b], g[np.ix_(b, a)]
    o = (at[0] - scale * window[0], at[1] - scale * window[2])
    for n in range(low, top + 1):
        if g.max() > n:
            s = (n - low) / (top - low)
            spots(c, x, y, g - n, tint(color, k[0] + (k[1] - k[0]) * s), o, scale, layer=BACK, back=tint(color, k[0] + (k[1] - k[0]) * max(0, s - 1 / (top - low))))
            if lines:
                for r in rings(x, y, g, n):
                    if len(r) > 5:
                        c.path([(o[0] + scale * u, o[1] + scale * v) for u, v in thin(r, 0.007)], color=color, width=0.45, layer=FILL)
    return lambda u, v: (o[0] + scale * u, o[1] + scale * v)


# ---------------------------------------------------------------------------------------------- things in space, seen from far away
def look(turn=0.0, tilt=0.0, first=((1, 0, 0), (0, 1, 0), (0, 0, 1))):
    """The turn of a molecule. first: the directions of the molecule that point to the right, up and out of the page before the turn."""
    return models.view(np.array(first, float).T, turn, tilt).T


def cast(f, frame, middle, u, v, near, far, steps=90):
    """Rays into the page. f(points) > 0 is inside. Gives the largest f of each ray, the point of it, and the first point inside."""
    w = np.linspace(near, far, steps)
    uu, vv = np.meshgrid(u, v)
    p = np.stack([np.broadcast_to(a, (steps, *uu.shape)) for a in (uu[None], vv[None], w[:, None, None])], axis=-1) @ frame + middle
    g = f(p)
    top = g.argmax(axis=0)
    first = np.where((g > 0).any(axis=0), (g > 0).argmax(axis=0), top)
    i, j = np.indices(uu.shape)
    a, b = np.maximum(first - 1, 0), first
    ga, gb = g[a, i, j], g[b, i, j]
    t = np.where((ga < 0) & (gb > 0), ga / (ga - gb + 1e-30), 1.0)
    w1 = w[a] + t * (w[b] - w[a])
    hit = np.stack([uu, vv, w1], axis=-1) @ frame + middle
    return g.max(axis=0), hit, w1


def sticks(c, structure, at, scale, frame, middle, r=0.17, names=False, color=GREY, width=1.6, layer=MARK):
    """A small molecule of balls and sticks, seen from far away."""
    a = atoms(structure)
    q = [(np.array(p) - middle) @ frame.T for _, p in a]
    spot = [(at[0] + scale * float(p[0]), at[1] + scale * float(p[1])) for p in q]
    for i, j in sorted(bonds_of(a), key=lambda t: q[t[0]][2] + q[t[1]][2]):
        c.segment(spot[i], spot[j], color=color, width=width, layer=layer)
    for i in sorted(range(len(a)), key=lambda t: q[t][2]):
        s = a[i][0]
        elements.atom(c, spot[i], s, r * (0.72 if s == "H" else 1), "symbol" if names else "none", layer=layer)
    return spot


@lru_cache
def wall_table(structure, wall):
    r = [x for x in our("walls") if x["structure"] == structure and float(x["density_au"]) == wall]
    t, p = sorted({float(x["theta_deg"]) for x in r}), sorted({float(x["phi_deg"]) for x in r})
    assert len(r) == len(t) * len(p) and t[0] == 3 and p[1] == 6
    f = lambda k: np.array([float(x[k]) for x in r]).reshape(len(t), len(p))  # noqa: E731
    out = []
    for a in (f("r_pm") / 100, f("potential_kJ_per_mol_e")):
        a = np.vstack([np.full(len(p), a[0].mean()), a, np.full(len(p), a[-1].mean())])        # the two poles
        out.append(np.hstack([a, a[:, :1]]))
    return out


def on_wall(structure, wall, d):
    """The distance of the wall from the centre in the directions d, and the potential there."""
    n = np.linalg.norm(d, axis=-1)
    t = np.degrees(np.arccos(np.clip(d[..., 2] / (n + 1e-12), -1, 1)))
    p = np.degrees(np.arctan2(d[..., 1], d[..., 0])) % 360
    a = np.where(t < 3, t / 3, np.where(t > 177, 30 + (t - 177) / 3, 1 + (t - 3) / 6))
    b = p / 6
    i, j = np.minimum(a.astype(int), 30), np.minimum(b.astype(int), 59)
    s, u = a - i, b - j
    return [(1 - s) * ((1 - u) * f[i, j] + u * f[i, j + 1]) + s * ((1 - u) * f[i + 1, j] + u * f[i + 1, j + 1]) for f in wall_table(structure, wall)]


def hue_of(v, top):
    """Red for a low potential, blue for a high one, white for zero; the full colour is reached at the number top."""
    k = max(-1.0, min(1.0, v / top))
    return tint(HIGH if k > 0 else LOW, 1 - 0.85 * abs(k))


def wall_at(c, structure, at, scale, frame, top, wall=0.001, n=110, steps=8, show=True, size=3.0):
    """The wall of a molecule with the colours of the potential. top: the potential in kJ/mol that gets the full colour. Gives the lowest and highest value."""
    a = atoms(structure)
    middle = np.mean([p for s, p in a if s != "H"], axis=0)
    u = np.linspace(-size, size, n)
    edge, hit, _ = cast(lambda p: on_wall(structure, wall, p - middle)[0] - np.linalg.norm(p - middle, axis=-1), frame, middle, u, u, size, -size)
    v = on_wall(structure, wall, hit - middle)[1]
    spots(c, u, u, edge, hue_of(0, top), at, scale, layer=BACK)
    for sign in (1, -1):
        spots(c, u, u, np.minimum(edge, 0.02 * sign * v), hue_of(sign * 0.5 * top / steps, top), at, scale, layer=BACK, back=hue_of(-sign * 0.5 * top / steps, top))
        for i in range(1, steps):
            f = np.minimum(edge, 0.02 * (sign * v - i * top / steps))
            if f.max() > 0:
                spots(c, u, u, f, hue_of(sign * (i + 0.5) * top / steps, top), at, scale, layer=BACK, back=hue_of(sign * (i - 0.5) * top / steps, top))
    for r in rings(u, u, edge, 0.0):
        c.path([(at[0] + scale * p, at[1] + scale * q) for p, q in thin(r, 0.006)], closed=True, color=GREY, width=0.8, layer=FILL)
    if show:
        sticks(c, structure, at, scale, frame, middle, r=0.13, width=1.0)
    t = wall_table(structure, wall)[1]
    return float(t.min()), float(t.max())


def colour_bar(c, x, y, w, top, steps=8, h=0.26, ticks=None, name="kJ/mol"):
    """The scale under a wall."""
    n = 2 * steps
    for i in range(n):
        c.path([(x + w * i / n, y), (x + w * (i + 1) / n, y), (x + w * (i + 1) / n, y + h), (x + w * i / n, y + h)], closed=True, color=None,
               fill=hue_of((i + 0.5 - steps) * top / steps, top), layer=BACK)
    rect(c, x, y, x + w, y + h, color=GREY, width=0.5)
    for t in (-top, 0, top) if ticks is None else ticks:
        a = x + w * (t + top) / (2 * top)
        c.segment((a, y), (a, y - 0.07), color=GREY, width=0.5)
        words(c, a, y - 0.27, (rf"$-{abs(t):g}$" if t < 0 else f"{t:g}") + (f" {name}" if name and t == top and False else ""), size=SMALL)


def points_potential(charges, places, at):
    """The potential of point charges in kJ/mol for one e; places and at in angstroms."""
    return sum(1389.4 * q / np.maximum(np.linalg.norm(at - np.array(p, float), axis=-1), 0.05) for q, p in zip(charges, places))


def map_of_points(c, charges, places, balls, at, scale, top, window, steps=8):
    """The potential of point charges in their plane with the colours of a scale. balls: the radius of each atom, white and without colours."""
    x, y = (np.linspace(a, b, 123)[1:-1] for a, b in (window[:2], window[2:]))            # spots adds the edge
    v = points_potential(charges, places, np.stack(np.meshgrid(x, y), axis=-1))
    box = [at[0] + scale * window[0], at[1] + scale * window[2], at[0] + scale * window[1], at[1] + scale * window[3]]
    c.path([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], closed=True, color=None, fill=hue_of(0, top), layer=BACK)
    for sign in (1, -1):
        for i in range(steps):
            f = np.clip((sign * v - (i + 0.25 * (i == 0)) * top / steps) / top, -1, 1)
            if f.max() > 0:
                spots(c, x, y, f, hue_of(sign * (i + 0.5) * top / steps, top), at, scale, layer=BACK, back=hue_of(sign * (i - 0.5) * top / steps, top) if i else hue_of(0, top))
    rect(c, *box, color=GREY, width=0.6)
    for (px, py), r in zip(places, balls):
        c.circle((at[0] + scale * px, at[1] + scale * py), scale * r, color=None, fill="white", layer=FILL)


# ---------------------------------------------------------------------------------------------- the orbitals of water, HF/STO-3G
@lru_cache
def _built():
    f = {}
    for r in our("functions"):
        f.setdefault(int(r["function"]), (int(r["atom"]) - 1, r["kind"], []))[2].append((float(r["exponent"]), float(r["factor"])))
    return [f[k] for k in sorted(f)]


def orbital(picture, number):
    """The seven coefficients of an orbital of water; picture is "levels" or "pairs", and number counts from 1."""
    r = [x for x in our("orbitals") if x["picture"] == picture and int(x["orbital"]) == number]
    assert len(r) == 7
    return np.array([float(x["coefficient"]) for x in r])


def level(number):
    return next(float(x["energy_eV"]) for x in our("orbitals") if x["picture"] == "levels" and int(x["orbital"]) == number)


def value(coefficients, points):
    """The orbital at the points (angstroms), in atomic units."""
    p = np.asarray(points, float) / 0.529177210903
    out = np.zeros(p.shape[:-1])
    a = [np.array(q) / 0.529177210903 for _, q in atoms("water")]
    for (i, kind, parts), k in zip(_built(), coefficients):
        d = p - a[i]
        r2 = (d ** 2).sum(axis=-1)
        g = sum(b * np.exp(-e * r2) for e, b in parts)
        out += k * g * (1 if kind == "s" else d[..., "xyz".index(kind)])
    return out


def lobes(c, coefficients, at, scale, frame, height=0.09, n=100, size=2.6, show=True):
    """An orbital of water in space: its walls at +height and -height, in two colours, darker where the wall turns away."""
    middle = np.array([0.0, 0.0, 0.2])
    u = np.linspace(-size, size, n)
    f = {s: cast(lambda p, s=s: s * value(coefficients, p) - height, frame, middle, u, u, size, -size) for s in (1, -1)}
    both = (f[1][0] > 0) & (f[-1][0] > 0)
    for s, color in ((1, PLUS), (-1, MINUS)):
        edge, hit, w = f[s]
        g = np.where(both, np.minimum(edge, 0.05 * (w - f[-s][2])), edge)
        if g.max() <= 0:
            continue
        e, slope = 0.01, []
        for a in np.eye(3):
            slope.append(s * (value(coefficients, hit + e * a) - value(coefficients, hit - e * a)))
        m = np.stack(slope, axis=-1)
        m = -m / (np.linalg.norm(m, axis=-1)[..., None] + 1e-12) @ frame.T
        light = m @ (np.array([-0.35, 0.5, 0.79]) / np.linalg.norm([-0.35, 0.5, 0.79]))
        spots(c, u, u, g, tint(color, 0.68), at, scale, edge=color, width=0.7, layer=FILL)
        for cut, k in ((0.75, 0.55), (0.45, 0.42), (0.15, 0.3)):
            spots(c, u, u, np.minimum(g, 0.1 * (cut - light)), tint(color, k), at, scale, back=tint(color, k + 0.13), layer=FILL)
    if show:
        sticks(c, "water", at, scale, frame, middle, r=0.15, width=1.2)


def heading(c, x, y, s, **kw):
    words(c, x, y, s, **kw)


def spread(values, gap):
    """Places for labels: as near as possible to the values, and never nearer to each other than gap."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    groups = []
    for i in order:
        groups.append([[i], values[i]])
        while len(groups) > 1 and groups[-1][1] - groups[-2][1] < gap * (len(groups[-1][0]) + len(groups[-2][0])) / 2:
            b, a = groups.pop(), groups.pop()
            n, m = len(a[0]), len(b[0])
            groups.append([a[0] + b[0], (n * a[1] + m * b[1]) / (n + m)])
    out = [0.0] * len(values)
    for g, middle in groups:
        for k, i in enumerate(g):
            out[i] = middle + gap * (k - (len(g) - 1) / 2)
    return out


def steps(low, high, step):
    """Round numbers for an axis that holds everything from low to high."""
    a, b = int(np.floor(low / step + 1e-9)), int(np.ceil(high / step - 1e-9))
    return [round(i * step, 6) for i in range(a, b + 1)]


def reach(line, low, high):
    """The numbers of a computed row, held inside the frame."""
    return [min(max(v, low), high) for v in line]


def true_minus(v, digits=2, plus=False):
    s = f"{abs(v):.{digits}f}"
    return s if float(s) == 0 else rf"$-{s}$" if v < 0 else f"$+{s}$" if plus else s


__all__ = [
    "BACK",
    "DEBYE",
    "FIELD",
    "FILL",
    "FLAT",
    "FORMULA",
    "FULL",
    "GRADIENT",
    "GREY",
    "HF",
    "HIGH",
    "HYBRID",
    "LOW",
    "MAIN",
    "MARK",
    "MEASURED",
    "MINUS",
    "MU",
    "PLUS",
    "RULES",
    "RULE_HUE",
    "RULE_NAME",
    "SETS",
    "SET_NAME",
    "SMALL",
    "WARN",
    "arrow",
    "atoms",
    "bond",
    "bonds_of",
    "card",
    "cast",
    "charges",
    "cloud",
    "colour_bar",
    "computed",
    "cos",
    "density_of_water",
    "dipole",
    "dipole_of",
    "dist",
    "exp",
    "finer",
    "free",
    "free_atom",
    "functions",
    "graph",
    "grid_table",
    "halves",
    "heading",
    "hue_of",
    "hypot",
    "in_plane",
    "level",
    "levels",
    "lobes",
    "log10",
    "look",
    "map_of_points",
    "measured",
    "np",
    "on_wall",
    "orbital",
    "our",
    "oxygen",
    "page",
    "pi",
    "pl",
    "plane",
    "points_potential",
    "price",
    "radians",
    "reach",
    "rect",
    "rings",
    "round_atoms",
    "rows",
    "sin",
    "spots",
    "spread",
    "sqrt",
    "steps",
    "sticks",
    "table",
    "thin",
    "through",
    "tint",
    "triangle",
    "true_minus",
    "value",
    "wall_at",
    "wall_table",
    "water_density",
    "words",
]
