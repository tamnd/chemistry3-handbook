"""Shared by the figures of O2, Chapter 3 "Nitrogen Meets Carbonyl": words, cards and axes, frames of a checked mechanism with R and Ph for the
parts that do not change, retinal with a nitrogen atom at its end, and the numbers of the chapter.

    d, at = frame(c, way, 1, 0.3, 5.0)                 # the first state of a record of mechanisms/, with its arrows
    d, at = general(c, "[CH3:1][N:2]", 1.0, 2.0, xy={...}, names={1: "R"})

Left out of the figures of this chapter, on purpose: some ketones and amines that a reader could look for, a reducing agent for an imine outside
a cell, amounts, times and temperatures of a reaction, and the substances of the lists of docs/plan/volumes/O2.md.
"""

import copy
import math

import numpy as np
from _o2 import CENTRE, IN, MOVES, OUT, PT, RICH, RIGHT, STRUT, TRAFFIC, WRONG, bent, both, corner, cross, hook, move, page, tint
from _o2_numbers import R as GAS

from chb import mechanism as mech
from chb import molecule as mole
from chb.figlib import FULL, figure, models, molecules
from chb.figlib.tikz import FILL, MARK, Canvas

WIDE = 2.54 * FULL
RT = GAS * 298.15
R3 = math.sqrt(3) / 2


# ---------------------------------------------------------------------------------------------- words, cards, axes
def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.4):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos)


def card(c, x0, y0, x1, y1, colour="muted", fill="white", width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=colour, width=width, layer=FILL, dash=dash)


def tag(c, x, y, text, colour="ink"):
    """A letter or a number in a small circle, the name of a frame."""
    c.circle((x, y), 0.23, color=colour, width=0.9, fill="white")
    c.text((x, y), r"\textbf{" + text + "}", color=colour)


def ce(text):
    """A formula in upright letters: ce("CH3NH2"), ce("H3O+"). A sign at the end is the charge."""
    text, q = (text[:-1], text[-1]) if text[-1] in "+-" else (text, "")
    text = "".join(f"_{{{s}}}" if s.isdigit() else "{=}" if s == "=" else "{-}" if s == "-" else s for s in text)
    return r"$\mathrm{" + text + "}" + (f"^{{{q}}}" if q else "") + "$"


def mark(c, p, colour, r=0.24, k=0.78):
    """A light spot behind an atom, in the colour of its part."""
    c.circle(tuple(p), r, n=48, fill=tint(colour, k), color=None, layer=FILL)


def ring(c, p, colour, r=0.22, width=1.1, dash="solid"):
    c.circle(tuple(p), r, color=colour, width=width, dash=dash, n=60)


def sign(c, x, y, kind="->", length=0.7):
    """The arrow of a reaction with its middle at (x, y)."""
    molecules.reaction_arrow(c, (x - length / 2, y), kind, length)


def axes(c, box, xlim, ylim, xticks=(), yticks=(), xlabel="", ylabel="", high=0.55):
    """The two axes of a graph in the box (x0, y0, x1, y1) of the page. A tick is a value or (value, words). Gives the function from (x, y) to
    the page."""
    x0, y0, x1, y1 = box

    def at(x, y):
        return x0 + (x1 - x0) * (x - xlim[0]) / (xlim[1] - xlim[0]), y0 + (y1 - y0) * (y - ylim[0]) / (ylim[1] - ylim[0])
    c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.7)
    for t in xticks:
        v, w = t if isinstance(t, tuple) else (t, f"${t}$")
        p = at(v, ylim[0])
        c.segment(p, (p[0], p[1] - 0.09), color="ink", width=0.6)
        words(c, p[0], p[1] - 0.3, w)
    for t in yticks:
        v, w = t if isinstance(t, tuple) else (t, f"${t}$")
        p = at(xlim[0], v)
        c.segment(p, (p[0] - 0.09, p[1]), color="ink", width=0.6)
        words(c, p[0] - 0.17, p[1], w, pos="left")
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - 0.75, xlabel)
    if ylabel:
        words(c, x0, y1 + high * 0.6, ylabel, pos="center" if len(ylabel) < 12 else "right")
    return at


# ---------------------------------------------------------------------------------------------- molecules
def step(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


def _general(c, mol, xy, at, names, colours, pairs, arrows, bond, letters, h, ink, charge, traffic):
    mol = mole.read(mol) if isinstance(mol, str) else copy.deepcopy(mol)
    if xy:
        mol.xy = [xy[a.map] for a in mol.atoms]
    if not any(a.map for a in mol.atoms):
        for i, a in enumerate(mol.atoms):
            a.map = i + 1
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    c.fixed = 1.0
    d = molecules.Drawn(mol, [np.asarray(at, float) + bond * np.asarray(p, float) for p in mol.xy])
    dotted = {index[n] for n in pairs}
    toward = {}
    for s, e in arrows:
        if len(s) == 1:
            i, goal = index[s[0]], index[next(n for n in e if n != s[0])]
            v = np.subtract(mol.xy[goal], mol.xy[i])
            if mol._bond(i, goal):
                used = [molecules._angle(np.subtract(mol.xy[j], mol.xy[i])) for j in mol._near(i)]
                v = molecules._turn(max((molecules._angle(v) + 75, molecules._angle(v) - 75),
                                        key=lambda t: (min(molecules._apart(t, u) for u in used), t)))
            toward[i] = molecules._angle(v)
    for i, a in enumerate(mol.atoms):
        n = a.map
        if n in names:                              # R, Ph, or an open end ("")
            if names[n]:
                t, w = molecules._symbol(names[n])
                near = mol._near(i)
                left = bool(near) and mol.xy[near[0]][0] > mol.xy[i][0] + 0.1          # the bond goes to the letter beside it
                first = names[n][-1:] if left else names[n][:1]
                shift = (w - molecules._symbol(first)[1]) / 2 * (-1 if left else 1)
                d.boxes[i] = [molecules._write(c, d.at[i] + (shift, 0), t, w, colours.get(n, "ink"))]
        elif a.symbol != "C" or n in letters or a.charge:
            side = h.get(n) or molecules._side(mol, i, i in dotted)
            d.boxes[i] = molecules._letters(c, d.at[i], a.symbol, a.h, side, colours.get(n, ink))
    for n, q in charge.items():                     # the charge as somebody wrote it, for a wrong drawing
        mol.atoms[index[n]].charge = q
    molecules._bonds(c, d, bond, set(), "lines")
    molecules._electrons(c, d, dotted, toward, ink)
    drawn = []
    for s, e in arrows:
        molecules.push(c, d, mech.Arrow(tuple(s), tuple(e)), index, color=TRAFFIC if traffic else "accent", others=drawn)
    return d, index


def general(c, mol, x, y, xy=None, names=None, colours=None, pairs=(), arrows=(), bond=0.72, letters=(), h=None, ink=None, charge=None,
            traffic=False, anchor=None, middle=False):
    """A drawing from a molecule, or from SMILES with a number at each atom and their places xy. Its left side is at x and its middle at y; with
    middle, its middle is at (x, y); with anchor, the atom of that number is at (x, y). names are the letters in the place of an atom
    ({22: "R"}; "" is an open end), arrows are pairs such as ((5,), (2, 5)), and traffic draws them grey: they move protons. Gives the drawing and
    the function at(n)."""
    say = (names or {}, colours or {}, pairs, arrows, bond, letters, h or {}, ink, charge or {}, traffic)
    d, index = _general(Canvas(), mol, xy, (0, 0), *say)
    if anchor is not None:
        p = (x - d.at[index[anchor]][0], y - d.at[index[anchor]][1])
    else:
        b = d.box
        p = (x - ((b[0] + b[2]) / 2 if middle else b[0]), y - (b[1] + b[3]) / 2)
    d, index = _general(c, mol, xy, p, *say)
    return d, lambda n: d.at[index[n]]


CHAIN, PHENYL = "[CH2:22][CH2:21][CH3:20]", "[cH:32]1[cH:33][cH:34][cH:35][cH:36][c:31]1"


def frame(c, way, k, x, y, arrows=True, pairs="all", names=None, only=None, **kw):
    """The state k of a mechanism of this chapter. The chain of three carbon atoms is R, and the ring of benzaldehyde is Ph. only are the pieces of
    the state that are drawn, by their places in the SMILES (from 0)."""
    s = way.states[k - 1]
    xy = {a.map: p for a, p in zip(s.mol.atoms, s.mol.xy, strict=True)}
    text = s.mol.smiles.replace(CHAIN, "[CH3:22]").replace(PHENYL, "[CH3:31]")
    if only is not None:
        text = ".".join(text.split(".")[i] for i in only)
    mol = mole.read(text)
    have = {a.map for a in mol.atoms}
    if pairs == "all":
        pairs = [a.map for i, a in enumerate(mol.atoms) if a.symbol not in "CH" and mol._free(i)]
    go = [(a.start, a.end) for a in s.arrows] if arrows else []
    named = {22: "R", 31: "Ph"} | (names or {})
    return general(c, mol, x, y, xy=xy, names={n: t for n, t in named.items() if n in have}, pairs=[n for n in pairs if n in have], arrows=go, **kw)


def sk(c, name, x, y, bond=0.62, left=False, turn=0, flip=False, **kw):
    """The skeletal formula of a record with its middle at (x, y), or its left side at x."""
    m = record(name) if isinstance(name, str) else name
    if turn or flip:
        m = turned(m, turn, flip)
    b = molecules.skeletal(Canvas(), m, (0, 0), bond=bond, **kw).box
    return molecules.skeletal(c, m, (x - (b[0] if left else (b[0] + b[2]) / 2), y - (b[1] + b[3]) / 2), bond=bond, **kw)


def turned(m, degrees=0, flip=False):
    """The same molecule with its drawing turned counterclockwise, after a turn over the vertical line. The wedges follow from the places."""
    m = copy.deepcopy(m)
    a = math.radians(degrees)
    m.xy = [((-x if flip else x), y) for x, y in m.xy]
    m.xy = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in m.xy]
    return m


def dye(bent_form, end="O"):
    """Retinal as a molecule with the numbers of its record, for general(). end is O for the aldehyde, N for the imine, NH for its ion; then the
    atom 22 is the first carbon atom of the lysine side chain."""
    m = copy.deepcopy(molecules.structure("structures/retinal-11-cis.yaml") if bent_form else molecules.structure("structures/retinal.yaml"))
    if end != "O":
        n, before = m.atoms[18], m.xy[17]
        n.symbol, n.charge, n.h = "N", int(end == "NH"), int(end == "NH")
        m.atoms.append(mole.Atom("C", h=3))
        m.bonds.append(mole.Bond(18, 21))
        x, y = m.xy[18]
        u = (x - before[0], y - before[1])
        m.xy.append((x + u[0], y - u[1]))
    for i, a in enumerate(m.atoms):
        a.map = i + 1
    return m


def wavy(c, p, direction, length=1.0, colour="muted", waves=3, high=0.07, width=1.2):
    """A wavy line from p: the chain goes on."""
    t = np.linspace(0, 1, 60)
    a = math.radians(direction)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    c.path([np.asarray(p, float) + length * s * u + high * math.sin(2 * math.pi * waves * s) * v for s in t], color=colour, width=width)


def balls(c, name, x, y, scale=0.3, turn=0, tilt=0, **kw):
    """The ball-and-stick model of a record with its middle at (x, y)."""
    models.molecule(c, record(name), turn, tilt, scale, at=(x, y), hydrogens=True, **kw)


# ---------------------------------------------------------------------------------------------- the dye in its pocket
# The heavy atoms of chain A in the crystal of rhodopsin from cattle, Protein Data Bank 1U19 (refs/pdb1u19.yaml), turned so that the chain lies
# along x: 1 to 20 retinal in the order of its record, 21 to 26 lysine 296 from the nitrogen atom to the chain of the protein, 27 to 31 the end of
# glutamate 113. The bonds have the numbers from 1.
POCKET = [
    ("C", -1.866, -1.797, -1.897), ("C", -2.779, -1.228, -0.835), ("C", -2.691, 0.022, -0.153), ("C", -3.888, 0.48, 0.798), ("C", -4.942,
    -0.621, 1.07), ("C", -5.189, -1.581, -0.052), ("C", -3.911, -2.216, -0.567), ("C", -4.678, 1.676, 0.204), ("C", -3.393, 0.894, 2.224),
    ("C", -1.475, 0.904, -0.282), ("C", -0.158, 0.613, -0.494), ("C", 1.033, 1.474, -0.518), ("C", 2.233, 0.815, -0.583), ("C", 3.548, 1.439,
    -0.536), ("C", 4.719, 0.696, -0.468), ("C", 5.072, -0.53, 0.3), ("C", 6.379, -0.862, 0.191), ("C", 7.086, -1.859, 0.929), ("C", 4.077,
    -1.301, 1.138), ("C", 0.823, 2.982, -0.468), ("N", 8.268, -2.255, 0.476), ("C", 9.19, -3.369, 0.786), ("C", 8.825, -4.848, 0.764), ("C",
    7.388, -5.285, 0.552), ("C", 7.332, -6.763, 0.241), ("C", 5.899, -7.173, 0.117), ("C", 11.141, 2.191, -3.09), ("C", 11.639, 1.072,
    -2.208), ("C", 10.516, 0.234, -1.657), ("O", 9.563, 0.836, -1.117), ("O", 10.583, -1.016, -1.76)]
TIES = [
    (1, 2, 1), (2, 3, 2), (3, 4, 1), (4, 5, 1), (5, 6, 1), (6, 7, 1), (7, 2, 1), (4, 8, 1), (4, 9, 1), (3, 10, 1), (10, 11, 2), (11, 12, 1),
    (12, 13, 2), (13, 14, 1), (14, 15, 2), (15, 16, 1), (16, 17, 2), (17, 18, 1), (16, 19, 1), (12, 20, 1), (18, 21, 2), (21, 22, 1), (22, 23,
    1), (23, 24, 1), (24, 25, 1), (25, 26, 1), (27, 28, 1), (28, 29, 1), (29, 30, 2), (29, 31, 1)]


def turn_bond(degrees):
    """The places of the 20 atoms of retinal with the angle of the chain at the bond 11-12 set to -degrees. The ring half stays, and all the other
    lengths and angles are those of the crystal, where the angle is 41 degrees."""
    q = np.array([p[1:] for p in POCKET[:20]])
    o, axis = q[13], (q[14] - q[13]) / np.linalg.norm(q[14] - q[13])
    b, d = q[12] - o, q[15] - q[14]
    v, w = b - (b @ axis) * axis, d - (d @ axis) * axis
    g = math.radians(-degrees) - math.atan2(np.cross(axis, v) @ w, v @ w)
    for i in range(15, 19):
        r = q[i] - o
        q[i] = o + r * math.cos(g) + np.cross(axis, r) * math.sin(g) + axis * (axis @ r) * (1 - math.cos(g))
    return q


def solid(atoms, bonds):
    """A molecule for the models: atoms are (symbol, x, y, z), and no hydrogen atoms are added."""
    return mole.Molecule("", [mole.Atom(a[0]) for a in atoms], [mole.Bond(a - 1, b - 1, n) for a, b, n in bonds],
                         record={"space": {"source": "1U19", "xyz": [list(a[1:]) for a in atoms]}})


# ---------------------------------------------------------------------------------------------- numbers of the chapter
def free(ph, pka):
    """The free part of an amine."""
    return 1 / (1 + 10.0 ** (pka - ph))


def rate(ph, pka, change=3.0):
    """The rate of the model with two steps in a row, as a part of the attack of a free amine: f h/(a + h)."""
    h, a = 10.0 ** -ph, 10.0 ** -change
    return free(ph, pka) * h / (a + h)


def top(pka, change=3.0):
    return (pka + change) / 2


def energy(nm):
    """The energy of one mole of particles of light, in kJ/mol."""
    return 0.1196265657 / (nm * 1e-9) / 1000


def band(x, middle, height=1.0, half=1900.0):
    """A band that is a bell on the scale of wave numbers, with its half width in 1/cm. Its form is drawn and not measured."""
    return height * np.exp(-math.log(2) * ((1e7 / x - 1e7 / middle) / half) ** 2)


__all__ = ["CENTRE", "Canvas", "FILL", "FULL", "IN", "MARK", "MOVES", "OUT", "POCKET", "PT", "R3", "RICH", "RIGHT", "RT", "STRUT", "TIES", "TRAFFIC", "WIDE", "WRONG",
           "axes", "balls", "band", "bent", "both", "card", "ce", "copy", "corner", "cross", "dye", "energy", "figure", "frame", "free", "general",
           "hook", "lines", "mark", "math", "mole", "models", "molecules", "move", "np", "page", "rate", "record", "ring", "sign", "sk", "solid", "step",
           "tag", "tint", "top", "turn_bond", "turned", "wavy", "words"]
