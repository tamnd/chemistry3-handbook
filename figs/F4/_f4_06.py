"""Shared by the figures of F4 Chapter 6: one centre with four groups, crosses, rings from the side, and models of ideal shape.

Each drawing with a hand in it knows which hand it shows. `hand` and `cross` compute it from the places of the groups and stop
when it is not the one that the figure asks for. `Ring` reads the hands from a record of structures/, so that a chair and a
Haworth ring show the molecule of the record. Lengths are in centimetres, and in angstroms for the models.
"""

import math

import numpy as np

from chb import molecule as mole
from chb.figlib import elements, models, molecules, tint
from chb.figlib.tikz import PT

COLOURS = "real"
LINE, WEDGE, SMALL, WIDTH = molecules.LINE, molecules.WEDGE, molecules.SMALL, molecules.WIDTH
CAP, GAP = molecules.CAP * SMALL * PT, 1.7 * PT
GOOD, BAD = "#0F6868", "#BE123C"

# A group is written with the atom that holds the bond first; on the left side of a drawing the order turns round.
GROUPS = {"H": ["H"], "CH3": ["C", "H3"], "NH2": ["N", "H2"], "COOH": ["C", "O", "O", "H"], "OH": ["O", "H"],
          "CHO": ["C", "H", "O"], "CH2OH": ["C", "H2", "O", "H"], "O": ["O"], "C": ["C"], "N": ["N"], "Cl": ["Cl"],
          "Br": ["Br"], "F": ["F"], "CH2": ["C", "H2"], "CH(CH3)2": ["C", "H", "(", "C", "H3", ")2"]}
CLAY = {"H": "white", "CH3": "black", "NH2": "blue", "COOH": "red"}       # the clay balls of the opening
ALANINE = ("NH2", "COOH", "CH3", "H")


def page(c, width, height, low=0.0):
    """The canvas in centimetres, with the lower left corner at (0, low). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, low, low + 2.54 * height)
    c.fixed = 1.0


def unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) or 1.0)


def polar(deg, r=1.0):
    return r * np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


# ------------------------------------------------------------------------------------------------ letters
def _part(s):
    if s.startswith(")"):
        return ")_{" + s[1:] + "}", 0.32 * SMALL + 0.465 * 6 + 0.5
    letters, digits = s.rstrip("0123456789"), s[len(s.rstrip("0123456789")):]
    w = sum(WIDTH.get(ch, 0.32) for ch in letters) * SMALL
    if digits:
        return rf"\mathrm{{{letters}}}_{{{digits}}}", w + 0.465 * len(digits) * 6 + 0.5
    return rf"\mathrm{{{letters}}}" if letters != "(" else "(", w


def width(name):
    return sum(_part(s)[1] for s in GROUPS[name]) * PT


def group(c, p, name, side="right", color=None):
    """The letters of a group. The atom that holds the bond has its middle at p. Gives the box of that atom."""
    parts = list(GROUPS[name])
    color = color or (elements.word_colour(parts[0]) if parts[0] in ("N", "O", "Cl", "Br", "F") else
                      elements.word_colour("O") if name == "COOH" or name == "CHO" else "ink")
    own = _part(GROUPS[name][0])[1] * PT
    if side == "left":
        parts = parts[::-1] if "(" not in parts else [*parts[2:], "CH"]
        own = own if parts[-1] != "CH" else _part("CH")[1] * PT
    done = [_part(s) for s in parts]
    total = sum(w for _, w in done) * PT
    x = p[0] + (total - own) / 2 * (1 if side == "right" else -1)
    c.label((x, p[1]), rf"\smash{{{''.join(t for t, _ in done)}}}\vphantom{{\mathrm{{H}}}}", pos="center", color=color,
            box=(total, CAP))
    return (p[0] - own / 2, p[1] - CAP / 2, p[0] + own / 2, p[1] + CAP / 2)


def clear(p, q, box):
    """How far a line from p to q goes before it is out of the box round p."""
    d = unit(np.asarray(q, float) - p)
    out = math.inf
    for k, lo, hi in ((0, box[0] - GAP, box[2] + GAP), (1, box[1] - GAP, box[3] + GAP)):
        if abs(d[k]) > 1e-9:
            out = min(out, max((lo - p[k]) / d[k], (hi - p[k]) / d[k]))
    return out


# ------------------------------------------------------------------------------------------------ lines
def bond(c, p, q, kind="-", color="ink", wide=WEDGE, line=LINE):
    """A line from p (the narrow end) to q. kind is "-" plain, "w" a full wedge, "h" a broken wedge, "~" a wavy line."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = unit(q - p)
    n, size = np.array([-u[1], u[0]]), np.linalg.norm(q - p)
    if kind == "w":
        c.path([p, q + wide * PT * n, q - wide * PT * n], color=color, width=0.2, closed=True, fill=color)
    elif kind == "h":
        count = max(5, round(size / (2.3 * PT)))
        for k in range(count):
            t = (k + 0.6) / (count - 0.4)
            m, half = p + t * (q - p), (0.35 + t * (wide + 0.1 - 0.35)) * PT
            c.segment(m - half * n, m + half * n, color=color, width=0.75 * line / LINE)
    elif kind == "~":
        turns = max(3, round(size / 0.16))
        t = np.linspace(0, 1, 20 * turns)
        c.path([p + s * (q - p) + 0.055 * math.sin(2 * math.pi * turns * s) * n for s in t], color=color, width=line)
    else:
        c.segment(p, q, color=color, width=line)


# ------------------------------------------------------------------------------------------------ one centre
def sign(names, places):
    """+1 or -1: the way round of the second, third and fourth name, as seen from the first. 0 when the drawing does not
    say. places are vectors in space by name."""
    return mole.handedness(list(range(4)), {names.index(k): tuple(v) for k, v in places.items()})


def _alanine_of_the_record():
    """The hand of L-alanine in structures/alanine-l.yaml, as `sign` counts it."""
    mol = molecules.structure("structures/alanine-l.yaml")
    full, xyz = mole.solid(mol)
    at = np.array(xyz)
    near = {"CH3": 0, "NH2": 2, "COOH": 3, "H": next(j for j in full._near(1) if full.atoms[j].symbol == "H")}
    return sign(ALANINE, {k: unit(at[j] - at[1]) for k, j in near.items()})


L_ALANINE = _alanine_of_the_record()


def hand(c, at, groups, want=None, size=0.8, color=None, stress=(), corner=True, names=ALANINE):
    """One carbon at `at` with its groups: {name: (angle in degrees, kind of line)}. want is "L", "D" or None: the hand that
    the figure says. stress has the names of groups that get a light disc."""
    o = np.asarray(at, float)
    depth = {"-": 0.0, "w": 0.8, "h": -0.8, "~": 0.0}
    places = {k: (*polar(a), depth[kind]) for k, (a, kind) in groups.items()}
    if want:
        got = sign(names, places)
        if got != (L_ALANINE if want == "L" else -L_ALANINE):
            raise ValueError(f"the drawing shows {got}, and the figure says {want}: {groups}")
    for k, (a, kind) in groups.items():
        end = o + polar(a, size)
        side = "left" if math.cos(math.radians(a)) < -0.35 else "right"
        if k in stress:
            c.circle(end, 0.27, n=32, color=None, fill=tint("accent", 0.78))
        box = group(c, end, k, side, color=color)
        bond(c, o, end - clear(end, o, box) * unit(end - o), kind)
    if not corner:
        c.circle(o, 0.05, n=16, color="ink", fill="ink")


# ------------------------------------------------------------------------------------------------ models
B, H_LENGTH = 1.53, 1.09                    # the bonds from carbon to carbon and to hydrogen, in angstroms
TETRA = math.degrees(math.acos(-1 / 3))     # 109.47 degrees


def ends(angle, b=B, theta=TETRA):
    """The distance of the first and the fourth atom of a chain with the turn angle `angle`, in angstroms."""
    along = b - 2 * b * math.cos(math.radians(theta))
    out = b * math.sin(math.radians(theta))
    return math.hypot(along, 2 * out * math.sin(math.radians(angle) / 2))


assert [round(ends(a), 2) for a in (0, 60, 180)] == [2.55, 2.93, 3.85]


def balls(c, o, places, scale=1.0, r=0.46, core=0.38, turn=0.0, tilt=0.0, names=True, stick=1.6, veil=()):
    """The clay model of one carbon: a grey ball in the middle and four balls in the colours of CLAY on toothpicks.
    The balls in veil stand behind a sheet of paper and are paler."""
    fills = {"white": "#FFFFFF", "black": "#3A3D42", "blue": "#2F6BD0", "red": "#C8403B"}
    parts = [(0.0, "core", np.zeros(2))]
    for k, v in places.items():
        q = models.view(np.asarray(v, float), turn, tilt)
        parts.append((float(q[2]), k, scale * q[:2]))
    o = np.asarray(o, float)
    for z, k, p in sorted(parts, key=lambda t: t[0] + (0.001 if t[1] != "core" else 0)):
        if k != "core" and z < 0:
            c.segment(o, o + p, color="#B08D57", width=stick)
        f = 1 + 0.14 * z
        c.circle(o + p, core if k == "core" else r * f, n=48, fill="#B9BEC6" if k == "core" else "#DCE8E8" if k in veil else fills[CLAY[k]], color="muted" if k in veil else "ink",
                 width=0.7)
        if k == "core":
            for z2, k2, p2 in parts:
                if k2 != "core" and z2 >= 0:
                    c.segment(o + (0.95 if z2 < 0.2 else 0.4) * core * unit(p2), o + p2, color="#B08D57", width=stick)
        elif names:
            c.text(o + p, CLAY[k], color="white" if CLAY[k] not in ("white",) else "ink")


TETRAHEDRON = {"up": (0.0, 1.0, 0.0), "left": (-0.816, -0.333, 0.471), "right": (0.816, -0.333, 0.471),
               "back": (0.0, -0.333, -0.943)}


# ------------------------------------------------------------------------------------------------ along a bond
SIN, COS = math.sin(math.radians(TETRA)), -math.cos(math.radians(TETRA))      # 0.943 and 1/3
SPOKE, STEP = B * SIN, B * COS                      # 1.44 and 0.51 angstroms: out from the bond, and along it


def clock(deg, r=1.0):
    """A direction on the face of a clock, by its angle from the top, with the clock."""
    return polar(90 - deg, r)


def _threes(a, away):
    """Three directions at one end: at the tetrahedral angle to -a, the first one opposite to `away`."""
    a = unit(a)
    p = unit(away - np.dot(away, a) * a)
    q = np.cross(a, p)
    return [COS * a + SIN * (math.cos(t) * -p + math.sin(t) * q) for t in np.radians((0, 120, 240))]


def butane(angle):
    """Butane of ideal shape with the turn angle `angle`, as seen along the bond from atom 2 to atom 3. Atom 1 is above
    and atom 4 stands `angle` degrees from it with the clock. The order of the atoms is that of the record."""
    c2, c3 = np.array([0, 0, B / 2]), np.array([0, 0, -B / 2])
    front = [np.array([*clock(t, SIN), COS]) for t in (0, 120, 240)]
    back = [np.array([*clock(angle + t, SIN), -COS]) for t in (0, 120, 240)]
    c1, c4 = c2 + B * front[0], c3 + B * back[0]
    rows = [c1, c2, c3, c4]
    rows += [c1 + H_LENGTH * d for d in _threes(c1 - c2, c3 - c2)]
    rows += [c2 + H_LENGTH * d for d in front[1:]] + [c3 + H_LENGTH * d for d in back[1:]]
    rows += [c4 + H_LENGTH * d for d in _threes(c4 - c3, c2 - c3)]
    out = np.array(rows)
    assert abs(np.linalg.norm(out[0] - out[3]) - ends(angle)) < 1e-9
    return out


def from_the_side(xyz):
    """The same places for an eye at the right angle to the bond: what was in front is now at the left."""
    xyz = np.asarray(xyz)
    return np.stack([-xyz[..., 2], xyz[..., 1], xyz[..., 0]], axis=-1)


def spokes(c, o, names, start, size, inner=0.0, color=None, line=LINE, left=()):
    """Three groups on the clock at o, the first at `start`, with the clock. inner is the radius where the lines begin.
    left are the places of names that go to the left of their line."""
    o = np.asarray(o, float)
    for k, name in enumerate(names):
        d = clock(start + 120 * k)
        end = o + size * d
        box = group(c, end, name, "left" if d[0] < -0.35 or k in left else "right", color=None if color is None or color == "ink" else color)
        c.segment(o + inner * d, end - clear(end, o, box) * d, color=color or "ink", width=line)


def eye(c, p, s=0.24):
    """An eye that looks to the right."""
    x, y = p
    c.path([(x - s, y), (x, y + 0.62 * s), (x + s, y), (x, y - 0.62 * s)], closed=True, smooth=False, width=0.8, fill="white")
    c.circle((x + 0.3 * s, y), 0.34 * s, n=24, fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ the hands of a record
FULLS = {}


def _solid(path):
    """The molecule with its hydrogens and the places of the atoms. A record with no places in space gives those of its
    drawing, with a wedge as the depth, and the hydrogens that the drawing hides have no place."""
    if path not in FULLS:
        mol = molecules.structure(path)
        if mol.record.get("space"):
            full, xyz = mole.solid(mol)
            FULLS[path] = (full, [np.array(p) for p in xyz], None)
        else:
            FULLS[path] = (mol, [np.array((*p, 0.0)) for p in mol.record["layout"]["xy"]], mole.wedges(mol))
    return FULLS[path]


def _way(path, centre, order):
    """+1 or -1: the hand of the centre for the neighbours in this order. None stands for the hydrogen."""
    full, at, wedge = _solid(path)
    places = {}
    for k, j in enumerate(order):
        if j is not None:
            places[k] = tuple(unit(at[j] - at[centre]) + (0, 0, 0 if wedge is None else 0.8 * wedge.get((centre, j), 0)))
    got = mole.handedness([0, 1, 2, 3], places)
    if not got:
        raise ValueError(f"{path}: the record gives no hand for the atom {centre + 1}")
    return got


def ladder(path, chain):
    """On which side of the Fischer cross the group stands that is not H, for each inner atom of the chain (numbers from 1,
    the first one above). The places of the record decide."""
    full = _solid(path)[0]
    up, down, left, right = (0, 1, -0.6), (0, -1, -0.6), (-1, 0, 0.6), (1, 0, 0.6)
    drawn = mole.handedness([0, 1, 2, 3], {0: up, 1: down, 2: left, 3: right})      # hydrogen left, the other right
    out = []
    for a, b, d in zip(chain, chain[1:], chain[2:]):
        rest = [j for j in full._near(b - 1) if j not in (a - 1, d - 1) and full.atoms[j].symbol != "H"]
        if len(rest) != 1:
            raise ValueError(f"{path}: the atom {b} has not one group beside the chain")
        h = next((j for j in full._near(b - 1) if full.atoms[j].symbol == "H"), None)
        out.append("right" if _way(path, b - 1, (a - 1, d - 1, h, rest[0])) == drawn else "left")
    return out


def sides(path, ring):
    """For each atom of the ring (numbers from 1): the number of the neighbour that points up and of the one that points
    down, None for a hydrogen. The ring runs with the clock as seen from above."""
    full, at, flat = _solid(path)
    if flat is not None:                    # a drawing with wedges: the reader looks down on it, a full wedge is up
        around = sum(at[a - 1][0] * at[b - 1][1] - at[b - 1][0] * at[a - 1][1] for a, b in zip(ring, [*ring[1:], ring[0]]))
        out = []
        for i in ring:
            rest = [j for j in full._near(i - 1) if j + 1 not in ring and full.atoms[j].symbol != "H"]
            lift = [flat.get((i - 1, j), 0) * (1 if around < 0 else -1) for j in rest]
            if len(rest) == 2 and 0 in lift:                # one of the two is a plain line: it stands against the other
                lift = [z or -sum(lift) for z in lift]
            row = {"up" if z > 0 else "down": j + 1 for z, j in zip(lift, rest) if z}
            if len(row) != len(rest):
                raise ValueError(f"{path}: the wedges do not say what is up at the atom {i}")
            out.append({"up": None, "down": None, **row} if rest else {})
        return out
    p = np.array([at[i - 1] for i in ring])
    n = -unit(sum(np.cross(p[k] - p.mean(0), p[(k + 1) % len(ring)] - p.mean(0)) for k in range(len(ring))))
    out = []
    for k, i in enumerate(ring):
        rest = [j for j in full._near(i - 1) if j + 1 not in ring]
        rest.sort(key=lambda j: -np.dot(at[j] - at[i - 1], n))
        out.append({} if len(rest) < 2 else
                   {w: (None if full.atoms[j].symbol == "H" else j + 1) for w, j in zip(("up", "down"), rest)})
    return out


def ring_groups(path, ring):
    """The groups of a ring of glucose for `haworth` and `draw_chair`: {corner: {"up": name, "down": name}}."""
    full = _solid(path)[0]

    def name(n):
        if n is None:
            return "H"
        return "OH" if full.atoms[n - 1].symbol == "O" else "CH2OH"

    return {k: {w: name(n) for w, n in two.items()} for k, two in enumerate(sides(path, ring)) if two}


# ------------------------------------------------------------------------------------------------ the cross of Fischer
def cross(c, o, rows, top, bottom, arm=0.75, step=0.95, color=None, stress=(), numbers=None, line=1.0, end=None, tint_oh=None):
    """The projection of Fischer: rows of (left, right) from above, the ends top and bottom. Gives the places of the centres.
    end is the length of the outer upright lines. tint_oh = {row: colour} gives the OH group of a row a colour."""
    o, end = np.asarray(o, float), end or step
    places = [o - (0, k * step) for k in range(len(rows))]
    for k, (p, row) in enumerate(zip(places, rows)):
        if k in stress:
            c.circle(p, 0.3, n=32, color=None, fill=tint("accent", 0.78))
        for name, s in zip(row, (-1, 1)):
            q = p + (s * arm, 0)
            box = group(c, q, name, "left" if s < 0 else "right", color=(tint_oh or {}).get(k, color) if name == "OH" else color)
            c.segment(p, q - (s * clear(q, p, box), 0), color="ink", width=line)
        if k:
            c.segment(places[k - 1], p, color="ink", width=line)
        if numbers:
            c.text(p + (0.17, 0.2), str(numbers[k]), color="mutedtext")
    for name, p, s in ((top, places[0], 1), (bottom, places[-1], -1)):
        q = p + (0, s * end)
        box = group(c, q, name, color=color)
        c.segment(p, q - (0, s * clear(q, p, box)), color="ink", width=line)
    return places


# ------------------------------------------------------------------------------------------------ rings
def chair(turn=-13.0, tilt=14.0, high=0, b=B):
    """The ideal chair on the page: the six corners, and for each the end of its upright (axial) and of its outward
    (equatorial) bond, all for a bond of length 1. The corners run with the clock as seen from above, corner 0 at the back
    right. The corners high, high + 2, high + 4 stand above the others."""
    r, z = math.sqrt(8 / 9), 1 / 6
    t = math.radians(tilt)

    def flat(p):
        return np.array([p[0], p[2] * math.cos(t) + p[1] * math.sin(t)])

    out = []
    for k in range(6):
        a = math.radians(60 - 60 * k + turn)
        s = 1 if (k - high) % 2 == 0 else -1
        u = np.array([math.cos(a), math.sin(a), 0])
        p = r * u + (0, 0, s * z)
        out.append((flat(p), flat(p + (0, 0, s)), flat(p + math.sqrt(8 / 9) * u - (0, 0, s / 3)), s, float(p[1])))
    return out


def draw_chair(c, o, groups, size=1.0, high=0, turn=None, tilt=14.0, letters=(), color=None, numbers=(), reach=0.85, line=1.0, bold=False,
               colors=None, stress=()):
    """A chair. groups = {corner: {"up": name, "down": name}}. The function finds which of the two is upright. letters are
    the corners with an atom of their own, as {0: "O"}. numbers are texts for the corners. colors = (upright, outward)."""
    o = np.asarray(o, float)
    turn = (-13.0 if high == 0 else 13.0) if turn is None else turn
    corners, letters = chair(turn, tilt, high), dict(letters)
    p = [o + size * q[0] for q in corners]
    boxes = {}
    for k in stress:
        c.circle(p[k], 0.24, n=32, color=None, fill=tint("accent", 0.78))
    for k, name in letters.items():
        boxes[k] = group(c, p[k], name)
    for k in range(6):
        a, b2, j = p[k], p[(k + 1) % 6], (k + 1) % 6
        d = unit(b2 - a)
        a2 = a + clear(a, b2, boxes[k]) * d if k in boxes else a
        b3 = b2 - clear(b2, a, boxes[j]) * d if j in boxes else b2
        c.segment(a2, b3, color="ink", width=2.4 if bold and k in (1, 2, 3) else line)
    for k, two in groups.items():
        _, axial, out, s, _ = corners[k]
        for way, name in two.items():
            upright = (way == "up") == (s > 0)
            q = p[k] + reach * size * ((axial if upright else out) - corners[k][0])
            col = color if colors is None else colors[0 if upright else 1]
            box = group(c, q, name, "left" if q[0] < p[k][0] - 0.2 else "right", color=col)
            c.segment(p[k], q - clear(q, p[k], box) * unit(q - p[k]), color=col or "ink", width=line)
    for k, words in dict(numbers).items():
        s, back = corners[k][3], k in (5, 0)
        dx = 0.13 * np.sign(p[k][0] - o[0]) if k in (1, 4) else 0.0 if (s > 0) == back else 0.13 * np.sign(o[0] - p[k][0])
        m = p[k] + (dx, -0.27 * s)          # on the side away from the upright bond
        c.text(m, words, color="mutedtext")
    return p


SIX = ((0.5, 0.6), (1.0, 0.0), (0.5, -0.6), (-0.5, -0.6), (-1.0, 0.0), (-0.5, 0.6))
FIVE = ((0.0, 0.62), (0.92, 0.14), (0.52, -0.56), (-0.52, -0.56), (-0.92, 0.14))
INNER = 0.46                                # the length of a bond that points into the ring of Haworth


def haworth(c, o, groups, size=1.05, reach=0.72, shape=SIX, oxygen=0, numbers=(), color=None, stress=(), line=1.0, flip=False,
            colors=None):
    """The ring of Haworth as seen a little from above, with the edge in front thick. groups as in `draw_chair`; colors gives
    a colour for a (corner, way). flip turns the ring round about its upright line, so that the numbers run against the clock."""
    o, n = np.asarray(o, float), len(shape)
    p = [o + size * np.array((-x if flip else x, y)) for x, y in shape]
    front = [k for k in range(n) if shape[k][1] < -0.3]
    for k in stress:
        c.circle(p[k], 0.24, n=32, color=None, fill=tint("accent", 0.78))
    box = {oxygen: group(c, p[oxygen], "O")} if oxygen is not None else {}
    w = 1.7 * PT
    for k in range(n):
        j = (k + 1) % n
        a, b2 = p[k], p[j]
        d = unit(b2 - a)
        if k in front and j in front:
            c.segment(a, b2, color="ink", width=3.4)
        elif k in front or j in front:
            near, far = (a, b2) if k in front else (b2, a)
            nn = np.array([-d[1], d[0]])
            c.path([far, near + w * nn, near - w * nn], color="ink", width=0.2, closed=True, fill="ink")
        else:
            a2 = a + clear(a, b2, box[k]) * d if k in box else a
            b3 = b2 - clear(b2, a, box[j]) * d if j in box else b2
            c.segment(a2, b3, color="ink", width=line)
    for k, two in groups.items():
        for way, name in two.items():
            s = 1 if way == "up" else -1
            q = p[k] + (0, s * (INNER if s * shape[k][1] < -0.3 else reach))
            col = (colors or {}).get((k, way), color)
            x = shape[k][0] * (-1 if flip else 1)
            b1 = group(c, q, name, "left" if x < -0.8 or (s > 0 and shape[k][1] < -0.3 and x > 0) else "right", color=col)
            c.segment(p[k], q - (0, s * clear(q, p[k], b1)), color=col or "ink", width=line)
    for k, words in dict(numbers).items():
        s, t = np.sign(o[0] - p[k][0]), np.sign(o[1] - p[k][1]) if abs(shape[k][1]) > 0.3 else 0
        m = p[k] + ((0.2 * s, 0.2 * t) if t else (0.34 * s, 0))
        c.text(m, words, color="mutedtext")
    return p


# ------------------------------------------------------------------------------------------------ five models for a problem
# Each model: the direction (in degrees) half way between the two balls in the page, those two, the front one, the back one.
FIVE_MODELS = ((90, "CH3", "NH2", "H", "COOH", "L"), (-90, "COOH", "CH3", "NH2", "H", "D"), (180, "H", "COOH", "CH3", "NH2", "L"),
               (0, "CH3", "NH2", "COOH", "H", "D"), (90, "H", "COOH", "NH2", "CH3", "D"))


def model_places(middle, one, two, front, back, want):
    """The four balls of a model in space, checked against the hand that is said."""
    near, far = polar(middle, math.sqrt(1 / 3)), polar(middle + 90, math.sqrt(2 / 3))
    out = {one: (*(near + far), 0.0), two: (*(near - far), 0.0), front: (*-near, math.sqrt(2 / 3)), back: (*-near, -math.sqrt(2 / 3))}
    if sign(ALANINE, out) != (L_ALANINE if want == "L" else -L_ALANINE):
        raise ValueError(f"the model {one}, {two}, {front}, {back} has the other hand")
    return out


# ------------------------------------------------------------------------------------------------ six moves of a cross
LACTIC = ("OH", "COOH", "CH3", "H")
UP, DOWN, LEFT, RIGHT = (0, 1, -0.6), (0, -1, -0.6), (-1, 0, 0.6), (1, 0, 0.6)
START = ("COOH", "H", "CH3", "OH")                  # above, right, below, left: the cross of L-lactic acid
MOVES = (("COOH", "CH3", "OH", "H"), ("OH", "COOH", "H", "CH3"), ("CH3", "OH", "COOH", "H"), ("COOH", "OH", "CH3", "H"),
         ("H", "COOH", "OH", "CH3"), ("CH3", "H", "COOH", "OH"))


def cross_hand(four, names=LACTIC):
    """The hand of a cross with the groups above, right, below and left."""
    return sign(names, dict(zip(four, (UP, RIGHT, DOWN, LEFT))))


def exchanges(four, start=START):
    """The smallest number of exchanges from the start to these four places: four less the number of closed rounds."""
    left, rounds = set(range(4)), 0
    while left:
        k = left.pop()
        rounds, j = rounds + 1, start.index(four[k])
        while j != k:
            left.discard(j)
            j = start.index(four[j])
    return 4 - rounds
