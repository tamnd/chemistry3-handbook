"""Shared by the figures of B2, Chapter 5: molecules as upright chains, and curved arrows that are checked.

    chain(c, x, y, G6P)                        # carbon atoms from top to bottom, each with its number in glucose
    s = State({"C4": (0, 0), "O4": (1, 0)}, {("C4", "O4"): 1}, {"O4": -1})
    t = s.push([("lone", "O4"), ("bond", "C4", "O4")])      # the next state follows from the arrows

A carbon atom is an open disc with the number that it had in glucose. After step 5 the two halves are the same molecule, and a
place has two numbers. A phosphate group on a chain is a full purple disc with a P, and the line to it is O and the bonds of O.
"""

import math

import numpy as np

from _b2 import CARBON, ELECTRON, GIBBS, GREY, LABEL, PHOSPHATE, PROTON, RIGHT, STRUT, WRONG, adp, atp, cross, hook, page, phosphate, tray
from _b2_plot import FINE, Plot, card, rect, words
from chb.figlib import FULL, figure, molecules, tint

INK = "ink"
NARROW = 5.0
ARROW = "#BE123C"
UPPER, LOWER = "white", "#E5E7EB"        # the carbon atoms 1 to 3, and 4 to 6
R0, STEP = 0.2, 0.62

# A chain from top to bottom: number of the atom, what stands at the left, what stands at the right, and the bond to the next one.
GLUCOSE = [("1", "H", "=O", 1), ("2", "H", "OH", 1), ("3", "HO", "H", 1), ("4", "H", "OH", 1), ("5", "H", "OH", 1), ("6", "H2", "OH", 0)]
G6P = GLUCOSE[:5] + [("6", "H2", "OP", 0)]
F6P = [("1", "H2", "OH", 1), ("2", "", "=O", 1)] + G6P[2:]
FBP = [("1", "H2", "OP", 1)] + F6P[1:]
DHAP = [("1", "H2", "OP", 1), ("2", "", "=O", 1), ("3", "H2", "OH", 0)]
GAP = [("4", "H", "=O", 1), ("5", "H", "OH", 1), ("6", "H2", "OP", 0)]
BOTH = ("3|4", "2|5", "1|6")


def twice(rows):
    """The same molecule after step 5, with the numbers of both halves."""
    return [(n, *r[1:]) for n, r in zip(BOTH, rows, strict=True)]


GAP2 = twice(GAP)
BPG = twice([("", "=O", "OP", 1), ("", "H", "OH", 1), ("", "H2", "OP", 0)])
PG3 = twice([("", "=O", "O-", 1), ("", "H", "OH", 1), ("", "H2", "OP", 0)])
PG2 = twice([("", "=O", "O-", 1), ("", "H", "OP", 1), ("", "H2", "OH", 0)])
PEP = twice([("", "=O", "O-", 1), ("", "", "OP", 2), ("", "H2", "", 0)])
PYRUVATE = twice([("", "=O", "O-", 1), ("", "", "=O", 1), ("", "H3", "", 0)])


def formula(rows):
    """C, H, O, P and charge of a chain, with PO3(2-) on the oxygen of a handle. It keeps the drawings honest."""
    n = {"C": 0, "H": 0, "O": 0, "P": 0, "q": 0}
    say = {"": {}, "H": {"H": 1}, "H2": {"H": 2}, "H3": {"H": 3}, "OH": {"O": 1, "H": 1}, "HO": {"O": 1, "H": 1}, "=O": {"O": 1}, "O-": {"O": 1, "q": -1},
           "OP": {"O": 4, "P": 1, "q": -2}}
    bonds = {"": 0, "H": 1, "H2": 2, "H3": 3, "OH": 1, "HO": 1, "=O": 2, "O-": 1, "OP": 1}
    before = 0
    for _, a, b, down in rows:
        n["C"] += 1
        assert bonds[a] + bonds[b] + before + down == 4, (a, b)
        before = down
        for part in (a, b):
            for k, v in say[part].items():
                n[k] += v
    return tuple(n.values())


assert formula(GLUCOSE) == (6, 12, 6, 0, 0) and formula(FBP) == (6, 10, 12, 2, -4)
assert formula(G6P) == formula(F6P) == (6, 11, 9, 1, -2) and formula(DHAP) == formula(GAP) == formula(GAP2) == (3, 5, 6, 1, -2)
assert formula(BPG) == (3, 4, 10, 2, -4) and formula(PG3) == formula(PG2) == (3, 4, 7, 1, -3)
assert formula(PEP) == (3, 2, 6, 1, -3) and formula(PYRUVATE) == (3, 3, 3, 0, -1)


def pee(c, x, y, r=0.17):
    """A phosphate group on a chain."""
    c.circle((x, y), r, fill=PHOSPHATE, color=PHOSPHATE, width=0.8)
    c.text((x, y), r"\textbf{P}", color="white", gap=0, size=FINE)


def disc(c, x, y, name, r=R0):
    """A carbon atom with its number."""
    if "|" in name:
        a, b = name.split("|")
        w = 1.55 * r
        c.rounded_rect(x - w, y - r, x + w, y + r, 0.98 * r, fill="white", color=CARBON, width=1.0)
        c.text((x, y), f"{a}, {b}", gap=0, size=FINE)
    else:
        c.circle((x, y), r, fill=LOWER if name.isdigit() and int(name) > 3 else UPPER, color=CARBON, width=1.0)
        if name:
            c.text((x, y), name, gap=0, size=FINE)


def side(c, x, y, what, s, r=R0, wide=False):
    """One group beside a carbon atom, at the left (s = -1) or at the right (s = 1)."""
    if not what:
        return
    e = r * (1.55 if wide else 1.0)
    a, b = x + s * e, x + s * (e + 0.2)
    if what == "=O":
        for d in (-0.045, 0.045):
            c.segment((a, y + d), (b, y + d), color=INK, width=0.9)
        c.text((b + s * 0.15, y), "O", gap=0, size=FINE)
    elif what == "OP":
        c.segment((a, y), (b, y), color=INK, width=0.9)
        c.text((b + s * 0.15, y), "O", gap=0, size=FINE)
        c.segment((b + s * 0.29, y), (b + s * 0.4, y), color=INK, width=0.9)
        pee(c, b + s * 0.56, y)
    elif what in ("H", "H2", "H3"):
        c.segment((a, y), (b, y), color=GREY, width=0.6)
        c.text((b + s * 0.13, y), {"H": "H", "H2": r"$\mathrm{H_2}$", "H3": r"$\mathrm{H_3}$"}[what], gap=0, size=FINE, color="mutedtext")
    else:
        c.segment((a, y), (b, y), color=INK, width=0.9)
        said = {"OH": "OH", "HO": "HO", "O-": r"$\mathrm{O^-}$"}[what]
        c.text((b + s * 0.03, y), said, pos="right" if s > 0 else "left", gap=0, size=FINE)


def chain(c, x, y, rows, step=STEP, r=R0, hide=()):
    """A molecule with its first carbon atom at (x, y) and the others below. hide has the atoms whose side groups are left out."""
    for k, (_, _, _, bond) in enumerate(rows):
        v = y - k * step
        for d in {0: (), 1: (0,), 2: (-0.05, 0.05)}[bond]:
            c.segment((x + d, v - r), (x + d, v - step + r), color=INK, width=1.1)
    for k, (name, a, b, _) in enumerate(rows):
        v = y - k * step
        if k not in hide:
            side(c, x, v, a, -1, r, "|" in name)
            side(c, x, v, b, 1, r, "|" in name)
        disc(c, x, v, name, r)


def number(c, x, y, n, colour=GREY, r=0.2, fill=None):
    """The number of a step in a small full square, so that nobody takes it for a carbon atom."""
    w = r * (1.25 if n > 9 else 1.0)
    c.rounded_rect(x - w, y - r, x + w, y + r, 0.05, fill=fill or colour, color=colour, width=0.8)
    c.text((x, y), rf"\textbf{{{n}}}", color="white" if not fill else colour, gap=0, size=FINE)


def gate(c, x, y, h=0.5, colour=GIBBS):
    """A step that nobody walks back: two green posts."""
    for s in (-1, 1):
        c.segment((x + 0.07 * s, y - h / 2), (x + 0.07 * s, y + h / 2), color=colour, width=2.0)


def curve(c, p, q, rise, colour=ARROW, width=1.2):
    """A curved arrow for a pair of electrons from p to q. It rises to the left of its way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    a, b = p + 0.15 * (q - p) + 1.33 * rise * n, q - 0.15 * (q - p) + 1.33 * rise * n
    t = np.linspace(0, 1, 28)[:, None]
    pts = (1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * a + 3 * (1 - t) * t ** 2 * b + t ** 3 * q
    molecules._tipped(c, pts, colour, width=width)
    return pts


class State:
    """Atoms with places, bonds with an order, and charges. Curved arrows turn one state into the next one."""

    def __init__(self, at, bonds, charge=None):
        self.at = {k: np.asarray(v, float) for k, v in at.items()}
        self.bonds = {frozenset(k): v for k, v in bonds.items()}
        self.charge = {k: v for k, v in (charge or {}).items() if v}

    def push(self, arrows, move=None):
        """The state after the arrows. An arrow goes from ("lone", a) or ("bond", a, b) to ("bond", b, c) or ("atom", b), always by
        the atom that both share."""
        bonds, q = dict(self.bonds), dict(self.charge)

        def add(a, n):
            q[a] = q.get(a, 0) + n

        for start, end in arrows:
            if start[0] == "bond":
                a, b = start[1:]
                key = frozenset((a, b))
                assert bonds.get(key, 0) >= 1, ("no bond", a, b)
                bonds[key] -= 1
                if end[0] == "bond":
                    keep = [x for x in (a, b) if x in end[1:]]
                    assert len(keep) == 1, (start, end)
                    keep = keep[0]
                else:
                    keep = end[1]
                add(b if keep == a else a, 1)
                if end[0] == "bond":
                    far = end[2] if end[1] == keep else end[1]
                    bonds[frozenset((keep, far))] = bonds.get(frozenset((keep, far)), 0) + 1
                    add(far, -1)
                else:
                    add(keep, -1)
            else:
                a = start[1]
                assert end[0] == "bond" and a in end[1:], (start, end)
                far = end[2] if end[1] == a else end[1]
                bonds[frozenset((a, far))] = bonds.get(frozenset((a, far)), 0) + 1
                add(a, 1)
                add(far, -1)
        return State({**self.at, **(move or {})}, {tuple(k): v for k, v in bonds.items() if v}, q)

    def total(self):
        return sum(self.charge.values())

    def draw(self, c, o=(0, 0), show=None, faint=(), charges=None):
        """Draw at the offset o. show maps an atom to its word: "@4" is a carbon atom with a number, "#" a phosphate group."""
        o, show = np.asarray(o, float), show or {}
        for key, n in self.bonds.items():
            a, b = sorted(key)
            if a not in self.at or b not in self.at or show.get(a) is False or show.get(b) is False:
                continue
            p, q = self.at[a] + o, self.at[b] + o
            u = (q - p) / np.linalg.norm(q - p)
            w = np.array([-u[1], u[0]])
            p, q = p + self.size(a, show, u) * u, q - self.size(b, show, u) * u
            for d in {1: (0,), 2: (-0.05, 0.05)}[n]:
                c.segment(tuple(p + d * w), tuple(q + d * w), color=GREY if key in faint else INK, width=1.1)
        for a, xy in self.at.items():
            said = show.get(a, a.rstrip("0123456789'"))
            if said is False:
                continue
            x, y = xy + o
            if said.startswith("@"):
                disc(c, x, y, said[1:])
            elif said == "#":
                pee(c, x, y)
            elif said:
                c.text((x, y), said, gap=0, size=FINE)
            n = self.charge.get(a, 0)
            if n and (charges is None or a in charges):
                self.sign(c, x, y, n, (charges or {}).get(a, (0.24, 0.22)))

    @staticmethod
    def sign(c, x, y, n, d):
        ink = WRONG if n < 0 else ELECTRON
        c.text((x + d[0], y + d[1]), {-1: r"$\boldsymbol{-}$", 1: r"$\boldsymbol{+}$", -2: r"$\boldsymbol{2-}$"}[n], color=ink, gap=0, size=FINE)

    @staticmethod
    def size(a, show, u):
        said = show.get(a, a.rstrip("0123456789'"))
        if said.startswith("@"):
            return R0
        if said == "#":
            return 0.17
        if not said:
            return 0.0
        n = len(said.replace(r"$\mathrm{", "").replace("}$", "").replace("_", "").replace("^", ""))
        return 0.17 + abs(u[0]) * 0.09 * (n - 1)

    def arrows(self, c, arrows, rises, o=(0, 0), show=None, colour=ARROW, ends=None):
        """Draw the arrows with their rises. ends may shift a start or an end: {(k, 0): (dx, dy)}."""
        o, show, ends = np.asarray(o, float), show or {}, ends or {}

        def place(e, other):
            if e[0] == "bond":
                return (self.at[e[1]] + self.at[e[2]]) / 2 + o
            p = self.at[e[1]] + o
            u = other - p
            u = u / np.linalg.norm(u)
            return p + (self.size(e[1], show, u) + 0.03) * u

        for k, ((a, b), rise) in enumerate(zip(arrows, rises, strict=True)):
            mid = [(self.at[e[1]] + self.at[e[-1]]) / 2 + o for e in (a, b)]
            p, q = place(a, mid[1]), place(b, mid[0])
            curve(c, p + np.asarray(ends.get((k, 0), (0, 0))), q + np.asarray(ends.get((k, 1), (0, 0))), rise, colour)


__all__ = ["ARROW", "BOTH", "BPG", "CARBON", "DHAP", "ELECTRON", "F6P", "FBP", "FINE", "FULL", "G6P", "GAP", "GAP2", "GIBBS", "GLUCOSE", "GREY", "INK", "LABEL", "LOWER",
           "NARROW", "PEP", "PG2", "PG3", "PHOSPHATE", "PROTON", "PYRUVATE", "Plot", "R0", "RIGHT", "STEP", "STRUT", "State", "WRONG", "adp", "atp", "card", "chain",
           "cross", "curve", "disc", "figure", "formula", "gate", "hook", "math", "np", "number", "page", "pee", "phosphate", "rect", "side", "tint", "tray", "twice", "words"]
