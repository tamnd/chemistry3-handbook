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


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)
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
    if side == "left" and "(" not in parts:
        parts = parts[::-1]
    done = [_part(s) for s in parts]
    total, own = sum(w for _, w in done) * PT, _part(GROUPS[name][0])[1] * PT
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
