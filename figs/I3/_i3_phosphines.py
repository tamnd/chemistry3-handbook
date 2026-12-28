"""The phosphines and carbenes of Chapter 6: their two numbers, their names on a page, their molecules in space, and cones.

    CONE["PPh3"], TEP["PPh3"]          # 145.0, 2068.9, from data/I3/phosphine-map
    mol = on_nickel("PPh3")            # nickel at zero, the phosphine upward, three carbon monoxide below
    cone(c, o, mol, 72.5, 4.6, turn=20, tilt=12, scale=0.4)

A molecule keeps the places of its crystal, with the records of the data folder. PH3, PF3 and PMe3 are built from typical distances and angles, and no
figure calls them measured. Lengths are in angstroms. Run the file to check it.
"""

import csv
import math
from pathlib import Path

from _i3 import CHLORINE, OTHER, PHOSPHINE
from _i3_complex import HUE, SIZE, Mol, add, seen, unit
from chb.figlib import tint

FOLDER = Path(__file__).resolve().parents[2] / "data" / "I3" / "phosphine-map" / "extract"
FAR = 2.28                                                            # from the metal to phosphorus in the definition of the cone angle
for _kind, _hue, _size in (("F", CHLORINE, 0.36), ("Br", CHLORINE, 0.5), ("I", CHLORINE, 0.56), ("S", OTHER, 0.42)):
    HUE.setdefault(_kind, _hue)
    SIZE.setdefault(_kind, _size)
HYDROGEN_R = 1.0                                                      # the radius of hydrogen that the data folder uses


def table(name):
    with (FOLDER / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


CONE = {r["phosphine"]: float(r["cone"]) for r in table("phosphines.csv")}
TEP = {r["phosphine"]: float(r["tep"]) for r in table("phosphines.csv")}
MIDDLE = {"PiPr3": r"P\,{}^{i}Pr_3", "PtBu3": r"P\,{}^{t}Bu_3", "P(o-Tol)3": r"P(\mathit{o}{-}Tol)_3", "P(C6F5)3": r"P(C_6F_5)_3", "P(CF3)3": r"P(CF_3)_3",
          "P(OMe)3": r"P(OMe)_3", "P(OPh)3": r"P(OPh)_3", "PHPh2": r"PHPh_2"}


def name(p):
    """The short name of a phosphine for the canvas."""
    return rf"$\mathrm{{{MIDDLE.get(p, p.replace('3', '_3').replace('2', '_2'))}}}$"


def share(angle):
    """The part of a sphere that a cone with this full angle covers from its tip."""
    return (1 - math.cos(math.radians(angle / 2))) / 2


# --- molecules

def record(number, hydrogen=True):
    """A molecule of atoms.csv in angstroms, with the first atom at zero. Gives the molecule and the labels."""
    rows = [r for r in table("atoms.csv") if r["record"] == str(number)]
    keep = [k for k, r in enumerate(rows) if hydrogen or r["kind"] != "H"]
    new = {k: i for i, k in enumerate(keep)}
    mol = Mol([(rows[k]["kind"], tuple(float(rows[k][a]) / 100 for a in "xyz")) for k in keep],
              [(new[int(j)], new[k]) for k in keep for j in rows[k]["bonded"].split() if int(j) in new])
    return mol, [rows[k]["label"] for k in keep]


def part(mol, first, wall):
    """The piece of a molecule that hangs on the atom first, without going through the atoms of wall."""
    got, todo = [first], [first]
    while todo:
        k = todo.pop()
        for i, j in mol.bonds:
            for a, b in ((i, j), (j, i)):
                if a == k and b not in got and b not in wall:
                    got.append(b)
                    todo.append(b)
    new = {k: i for i, k in enumerate(got)}
    return Mol([mol.atoms[k] for k in got], [(new[i], new[j]) for i, j in mol.bonds if i in new and j in new])


def upright(mol, metal=None):
    """The phosphine with phosphorus (atom 0) at zero and the metal straight below. Without a metal the axis is the one between the three bonds."""
    p = mol.atoms[0][1]
    if metal is None:
        arms = [unit(add(mol.atoms[j if i == 0 else i][1], p, -1)) for i, j in mol.bonds if 0 in (i, j)]
        z = unit([sum(a[k] for a in arms) for k in range(3)])
    else:
        z = unit(add(p, metal, -1))
    h = (1.0, 0.0, 0.0) if abs(z[0]) < 0.8 else (0.0, 1.0, 0.0)
    x = unit(add(h, z, -sum(a * b for a, b in zip(h, z, strict=True))))
    y = (z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0])
    return Mol([(k, tuple(sum(a * b for a, b in zip(add(q, p, -1), w, strict=True)) for w in (x, y, z))) for k, q in mol.atoms], mol.bonds)


def three_arms(kind, far, between, tip=None):
    """PX3 with phosphorus at zero: the distance and the angle between two arms. tip is (kind, far) for three atoms on each arm, one of them turned inward."""
    lean = math.asin(2 / math.sqrt(3) * math.sin(math.radians(between / 2)))
    m = Mol().atom("P", (0, 0, 0))
    for a in (0, 120, 240):
        b = math.radians(a)
        way = (math.sin(lean) * math.cos(b), math.sin(lean) * math.sin(b), math.cos(lean))
        k = len(m.atoms)
        m.atom(kind, [far * w for w in way], 0)
        if tip:
            u = (math.cos(lean) * math.cos(b), math.cos(lean) * math.sin(b), -math.sin(lean))          # outward and down
            v = (way[1] * u[2] - way[2] * u[1], way[2] * u[0] - way[0] * u[2], way[0] * u[1] - way[1] * u[0])
            for t in (0, 120, 240):
                s = math.radians(t)
                side = add([math.cos(s) * q for q in u], v, math.sin(s))
                m.atom(tip[0], add(add([far * w for w in way], way, tip[1] / 3), side, tip[1] * math.sqrt(8) / 3), k)
    return m


def phosphine(which, hydrogen=True):
    """The phosphine with phosphorus at zero and its metal straight below."""
    if which in ("PH3", "PF3", "PMe3"):
        m = {"PH3": lambda: three_arms("H", 1.42, 93.5), "PF3": lambda: three_arms("F", 1.55, 99.0),
             "PMe3": lambda: three_arms("C", 1.84, 99.0, ("H", 1.09))}[which]()
        return m if hydrogen or which == "PH3" else Mol([a for a in m.atoms if a[0] != "H"], [(0, k) for k in (1, 2, 3)])
    number, label = {"PPh3": (2010658, "P1"), "PtBu3": (2000979, "P"), "PCy3": (4114645, "P1")}[which]
    mol, labels = record(number, hydrogen)
    if number == 2010658:
        return upright(mol)
    return upright(part(mol, labels.index(label), {0}), mol.atoms[0][1])


def on_metal(which, metal="Ni", far=FAR, ways=(), hydrogen=False, spin=0.0):
    """A metal at zero with the phosphine upward and carbon monoxide in each of the ways."""
    m = Mol().atom(metal, (0, 0, 0))
    for w in ways:
        m.carbonyl(0, w, 1.79)
    n, p = len(m.atoms), phosphine(which, hydrogen)
    a = math.radians(spin)
    m.atoms += [(k, (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z + far)) for k, (x, y, z) in p.atoms]
    m.bonds += [(0, n)] + [(i + n, j + n) for i, j in p.bonds]
    return m


BELOW = tuple((math.sqrt(8) / 3 * math.cos(math.radians(a)), math.sqrt(8) / 3 * math.sin(math.radians(a)), -1 / 3) for a in (0, 120, 240))


def on_nickel(which, hydrogen=False, spin=0.0):
    return on_metal(which, "Ni", FAR, BELOW, hydrogen, spin)


# --- cones

def hull(pts):
    pts = sorted({(round(x, 6), round(y, 6)) for x, y in pts})

    def half(row):
        out = []
        for p in row:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) <= (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]):
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def rim(axis, half, long, n=72):
    """The rim of a cone with its tip at zero: half is the half angle in degrees, long the way from the tip along the wall."""
    z = unit(axis)
    h = (1.0, 0.0, 0.0) if abs(z[0]) < 0.8 else (0.0, 1.0, 0.0)
    x = unit(add(h, z, -sum(a * b for a, b in zip(h, z, strict=True))))
    y = (z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0])
    s, t = long * math.sin(math.radians(half)), long * math.cos(math.radians(half))
    return [add(add([t * k for k in z], x, s * math.cos(2 * math.pi * i / n)), y, s * math.sin(2 * math.pi * i / n)) for i in range(n)]


def cone(c, o, axis, half, long, turn=20.0, tilt=12.0, scale=0.4, hue=PHOSPHINE, light=0.8, opacity=0.55, front=False):
    """A cone with its tip at o. Draw it before the molecule; with front=True only the near half of the rim is drawn, after the molecule."""
    at = [seen(p, turn, tilt) for p in rim(axis, half, long)]
    put = [(o[0] + scale * x, o[1] + scale * y) for x, y, _ in at]
    if front:
        middle = sum(z for *_, z in at) / len(at)
        run = [k for k, (*_, z) in enumerate(at) if z >= middle - 1e-9]
        start = next((k for k in run if (k - 1) % len(at) not in run), run[0])
        c.path([put[(start + k) % len(at)] for k in range(len(run))], color=hue, width=1.2)
        return
    c.polygon(hull([o, *put]), fill=tint(hue, light), color=hue, width=0.8, opacity=opacity)
    c.polygon(put, color=hue, width=0.8, dash="dashed")


def drop(c, o, degrees, long, wide, **kw):
    """One lobe of a cloud with its tip at o: the direction on the page, the length and the width."""
    a = math.radians(degrees)
    pts = []
    for k in range(48):
        t = 2 * math.pi * k / 48
        u, v = long * (1 - math.cos(t)) / 2, 0.65 * wide * math.sin(t) * math.sin(t / 2)
        pts.append((o[0] + u * math.cos(a) - v * math.sin(a), o[1] + u * math.sin(a) + v * math.cos(a)))
    c.polygon(pts, **kw)


def check():
    assert len(CONE) == len(TEP) == 16 and CONE["PPh3"] == 145 and TEP["PCy3"] == 2056.4
    assert abs(share(145) - 0.3496) < 1e-4 and abs(share(182) - 0.5087) < 1e-4
    for which, n in (("PH3", 4), ("PF3", 4), ("PMe3", 13), ("PPh3", 34), ("PtBu3", 40), ("PCy3", 52)):
        m = phosphine(which)
        assert len(m.atoms) == n and m.atoms[0] == ("P", m.atoms[0][1]) and math.hypot(*m.atoms[0][1]) < 1e-9
        assert min(z for _, (_, _, z) in m.atoms[1:4]) > -0.6
    m = on_nickel("PMe3", hydrogen=True)
    assert abs(math.dist(m.atoms[0][1], m.atoms[7][1]) - FAR) < 1e-9
    halves = []                                                       # the ideal PMe3 of the data notes: 123.7 degrees with one hydrogen inward
    for first in (0, 1, 2):
        best = 0
        for k, (kind, p) in enumerate(m.atoms):
            if kind == "H" and (k - 7 - 1) // 4 == first:
                d = math.hypot(*p)
                best = max(best, math.degrees(math.acos(p[2] / d) + math.asin(HYDROGEN_R / d)))
        halves.append(best)
    assert abs(2 / 3 * sum(halves) - 123.7) < 0.2, halves
    print("the phosphines of I3: checked")


if __name__ == "__main__":
    check()
