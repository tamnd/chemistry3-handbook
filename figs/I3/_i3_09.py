"""Shared by the figures of I3, Chapter 9: the numbers, the cube of methyllithium from COD 4066277, and small drawings of magnesium with its groups.

    draw(c, (3.0, 3.0), cube(), 25, 18, 0.6, letters=("Li",))
    magnesium(c, 3.0, 3.0, "RX")             # one magnesium atom with a carbon group and a halogen
    pair(c, 3.0, 3.0)                        # two units held together by two halogens

The places of the atoms are those of data/I3/metal-carbon-bonds/extract/cube.csv, in angstroms. Run the file to check the numbers.
"""

import math

import _i3_complex
from _i3 import CARBON, CHLORINE, DISC, EDGE, say
from _i3_complex import Mol, laid
from chb.figlib import tint

EN = {"K": 0.82, "Na": 0.93, "Li": 0.98, "Mg": 1.31, "Al": 1.61, "Zn": 1.65, "Cd": 1.69, "Si": 1.90, "Sn": 1.96, "Hg": 2.00, "B": 2.04, "Pb": 2.33,
      "C": 2.55, "Cl": 3.16}
_i3_complex.HUE["Br"], _i3_complex.SIZE["Br"] = "#9F1239", 0.5
GROUP, HALOGEN = CARBON, CHLORINE                                       # a carbon group R and a halogen X in the flat drawings

# --- the cube

CARBONS = ((0.0, 0.0, -2.234), (1.530, -1.450, 0.733), (0.491, 2.050, 0.733), (-2.021, -0.600, 0.733))
LITHIUMS = ((0.0, 0.0, 1.549), (1.407, 0.434, -0.505), (-1.079, 1.001, -0.505), (-0.327, -1.435, -0.505))
HYDROGENS = ((0.585, -0.641, -2.517), (0.262, 0.827, -2.517), (-0.847, -0.187, -2.517),
             (1.140, -2.240, 1.074), (1.369, 2.108, 1.074), (-2.510, 0.132, 1.074), (2.133, -1.828, 0.120), (0.517, 2.762, 0.120),
             (-2.650, -0.933, 0.120), (2.119, -1.237, 1.420), (0.012, 2.454, 1.420), (-2.131, -1.217, 1.420))
BEHIND = (0.0, 0.0, -4.647)                                             # the lithium atom of the next cube behind the first carbon atom


def cube(hydrogens=True, sticks=True):
    """The cube with one face nearly level: carbon atoms 0 to 3, lithium atoms 4 to 7, then the hydrogen atoms."""
    m = Mol()
    for p in CARBONS:
        m.atom("C", p)
    for p in LITHIUMS:
        m.atom("Li", p, *([k for k in range(4) if math.dist(p, CARBONS[k]) < 2.6] if sticks else []))
    if hydrogens:
        for p in HYDROGENS:
            m.atom("H", p, min(range(4), key=lambda k: math.dist(p, CARBONS[k])))
    a, b = (tuple(q - r for q, r in zip(LITHIUMS[k], CARBONS[0], strict=True)) for k in (1, 2))
    return laid((m.atoms, m.bonds), (0.0, 0.0, -0.2), a, b)


# --- magnesium with its groups, flat

def ball(c, x, y, kind, r=0.2):
    """R, X, Mg or another sign in a small circle."""
    hue = {"R": GROUP, "X": HALOGEN, "Cl": HALOGEN, "O": "#C2410C"}.get(kind)
    c.circle((x, y), r, fill=tint(hue, 0.7) if hue else DISC, color=hue or EDGE, width=1.0)
    c.label((x, y), rf"\mathrm{{{kind}}}", pos="center", gap=0, size="small", tick=True)


def magnesium(c, x, y, groups="RX", angle=0.0, far=0.62, r=0.2, metal="Mg", big=0.27):
    """A metal atom with two groups on a line."""
    a = math.radians(angle)
    for sign, kind in ((-1, groups[0]), (1, groups[1])):
        p = (x + sign * far * math.cos(a), y + sign * far * math.sin(a))
        c.segment((x, y), p, color="#7B8797", width=2.2)
        ball(c, *p, kind, r)
    ball(c, x, y, metal, big)


def pair(c, x, y, angle=0.0, s=1.0, r=0.2, big=0.27):
    """Two units RMgX with the two halogens as bridges."""
    a = math.radians(angle)
    turn = lambda p: (x + s * (p[0] * math.cos(a) - p[1] * math.sin(a)), y + s * (p[0] * math.sin(a) + p[1] * math.cos(a)))
    mg, x2, r2 = [turn((k * 0.48, 0)) for k in (-1, 1)], [turn((0, k * 0.42)) for k in (-1, 1)], [turn((k * 1.1, 0)) for k in (-1, 1)]
    for k in range(2):
        c.segment(mg[k], r2[k], color="#7B8797", width=2.2)
        for q in x2:
            c.segment(mg[k], q, color="#7B8797", width=2.2)
    for k in range(2):
        ball(c, *r2[k], "R", r)
        ball(c, *x2[k], "X", r)
        ball(c, *mg[k], "Mg", big)


def share(constant):
    """The share of RMgX for a constant, with as many carbon groups as halogens."""
    return 1 / (1 + 2 * math.sqrt(constant))


def words(c, x, y, lines, step=0.42, **kw):
    """Lines of text below each other, the first one at y."""
    for k, line in enumerate(lines):
        say(c, x, y - k * step, line, **kw)


def check():
    d = sorted(100 * math.dist(p, q) for p in CARBONS for q in LITHIUMS)
    assert 223.0 < d[0] and d[11] < 227.2 and d[12] > 350
    li = [100 * math.dist(p, q) for i, p in enumerate(LITHIUMS) for q in LITHIUMS[:i]]
    assert 251 < min(li) and max(li) < 256
    assert abs(100 * math.dist(CARBONS[0], BEHIND) - 241.3) < 0.1
    m = cube()
    assert len(m.bonds) == 24 and all(math.dist(m.atoms[i][1], m.atoms[j][1]) < 2.3 for i, j in m.bonds)
    assert [round(100 * share(k), 1) for k in (0.01, 0.0025, 0.25, 4)] == [83.3, 90.9, 50.0, 20.0]
    print("Chapter 9 of I3: checked", round(d[0], 1), round(d[11], 1), round(min(li), 1), round(max(li), 1))


if __name__ == "__main__":
    check()
