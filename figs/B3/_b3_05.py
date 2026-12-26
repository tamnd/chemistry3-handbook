"""Shared by the figures of B3 Chapter 5: the letters as flat rings, curved arrows that are checked, and the sugar.

    m = letter("G", frame((4, 2), 0.5))             # a base as a molecule; frame puts it at its place in a pair
    m.draw(c, hot={"O6"}, sugar=True)
    n = m.push([(("lone", "O"), ("bond", "O", "C4"))])     # the next state follows from the arrows
    sugar_ring(c, 3, 1)                              # the sugar as a small pentagon

"M" is C with a methyl group at C5, and "O" is 8-oxoguanine. Lengths of the bases are in angstroms, the canvas is in centimetres.
"""

import math
import re

import numpy as np
from _b3 import STRUT, WRONG, tint
from _b3_strand import BONE, SUGAR, base, end, phosphate, sugar
from chb.figlib import elements, molecules
from chb.figlib.molecules import _write
from chb.figlib.tikz import FILL as BACK

HOT = WRONG
PAIR = 1.64                              # from sugar to sugar of the two strands of a comb
CM = 2.54 / 72.27
WIDE = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75}
ROOM = 0.17

# Mean flat bases in the frame of a pair, in angstroms: y runs along the pair, x to the wide groove. The same places as in B1, Chapter 12.
ATOMS = {
    "A": {"C1'": (-2.48, 5.35), "N9": (-1.29, 4.50), "C8": (0.02, 4.90), "N7": (0.88, 3.90), "C5": (0.07, 2.77), "C6": (0.37, 1.40), "N6": (1.61, 0.91),
          "N1": (-0.67, 0.53), "C2": (-1.91, 1.02), "N3": (-2.32, 2.29), "C4": (-1.27, 3.12)},
    "G": {"C1'": (-2.48, 5.40), "N9": (-1.29, 4.55), "C8": (0.02, 4.96), "N7": (0.87, 3.97), "C5": (0.07, 2.83), "C6": (0.42, 1.46), "O6": (1.55, 0.96),
          "N1": (-0.70, 0.64), "C2": (-2.00, 1.09), "N2": (-2.95, 0.14), "N3": (-2.34, 2.36), "C4": (-1.27, 3.18)},
    "C": {"C1'": (-2.48, 5.40), "N1": (-1.29, 4.54), "C2": (-1.47, 3.16), "O2": (-2.63, 2.71), "N3": (-0.39, 2.34), "C4": (0.84, 2.87), "N4": (1.88, 2.03),
          "C5": (1.06, 4.28), "C6": (-0.02, 5.07)},
    "T": {"C1'": (-2.48, 5.35), "N1": (-1.28, 4.50), "C2": (-1.46, 3.14), "O2": (-2.56, 2.61), "N3": (-0.30, 2.41), "C4": (0.99, 2.90), "O4": (1.94, 2.12),
          "C5": (1.11, 4.34), "C7": (2.47, 4.96), "C6": (-0.02, 5.06)},
}
ATOMS["U"] = {k: v for k, v in ATOMS["T"].items() if k != "C7"}
ATOMS["M"] = {**ATOMS["C"], "C7": (2.41, 4.93)}
ATOMS["O"] = {**ATOMS["G"], "O8": (0.40, 6.13)}
BONDS = {
    "A": "C1'-N9 N9-C8 C8=N7 N7-C5 C5=C4 C4-N9 C5-C6 C6=N1 N1-C2 C2=N3 N3-C4 C6-N6",
    "G": "C1'-N9 N9-C8 C8=N7 N7-C5 C5=C4 C4-N9 C5-C6 C6=O6 C6-N1 N1-C2 C2=N3 N3-C4 C2-N2",
    "O": "C1'-N9 N9-C8 C8-N7 C8=O8 N7-C5 C5=C4 C4-N9 C5-C6 C6=O6 C6-N1 N1-C2 C2=N3 N3-C4 C2-N2",
    "C": "C1'-N1 N1-C2 C2=O2 C2-N3 N3=C4 C4-N4 C4-C5 C5=C6 C6-N1",
    "U": "C1'-N1 N1-C2 C2=O2 C2-N3 N3-C4 C4=O4 C4-C5 C5=C6 C6-N1",
}
BONDS["T"] = BONDS["U"] + " C5-C7"
BONDS["M"] = BONDS["C"] + " C5-C7"
SAID = {"A": {"N6": "NH2"}, "G": {"N1": "NH", "N2": "NH2"}, "O": {"N1": "NH", "N2": "NH2", "N7": "NH"}, "C": {"N4": "NH2"}, "M": {"N4": "NH2", "C7": "CH3"},
        "U": {"N3": "NH"}, "T": {"N3": "NH", "C7": "CH3"}}
SIX, FIVE = ("N1", "C2", "N3", "C4", "C5", "C6"), ("C4", "C5", "N7", "C8", "N9")
EDGES = {"A": (("N6", "give"), ("N1", "take")), "T": (("O4", "take"), ("N3", "give")), "U": (("O4", "take"), ("N3", "give")),
         "G": (("O6", "take"), ("N1", "give"), ("N2", "give")), "C": (("N4", "give"), ("N3", "take"), ("O2", "take"))}
FORMULA = {"A": (5, 5, 5, 0), "G": (5, 5, 5, 1), "O": (5, 5, 5, 2), "C": (4, 5, 3, 1), "M": (5, 7, 3, 1), "U": (4, 4, 2, 2), "T": (5, 6, 2, 2)}       # C, H, N, O


def words(c, x, y, text, pos="center", colour="ink", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, pos=pos, color=colour, gap=0, **kw)


def frame(o, size, right=False):
    """The place on the page of a point of the frame of a pair, for the left or for the right letter."""
    s = 1 if right else -1
    return lambda p: np.array([o[0] + s * size * p[1], o[1] + size * p[0]])


def group(c, p, letters, side="right", colour=None):
    """A group of letters with the atom of its bond at p. side is where the rest goes."""
    row = [(a, (sum(WIDE.get(ch, 5.0) for ch in a) + (4.7 * len(n) if n else 0)) * CM, rf"\mathrm{{{a}}}" + (f"_{{{n}}}" if n else ""))
           for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", letters)]
    if side == "left":
        row = [*row[1:], row[0]]
    own = WIDE.get(row[0 if side == "right" else -1][0], 6.5) * CM
    x = p[0] - own / 2 if side == "right" else p[0] + own / 2 - sum(r[1] for r in row)
    for a, w, tex in row:
        _write(c, (x + w / 2, p[1]), tex, w, colour or (elements.word_colour(a) if a in ("O", "N") else "ink"))
        x += w


def curve(c, p, q, rise, colour=HOT, width=1.2):
    """A curved arrow for a pair of electrons from p to q. It rises to the left of its way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    a, b = p + 0.15 * (q - p) + 1.33 * rise * n, q - 0.15 * (q - p) + 1.33 * rise * n
    t = np.linspace(0, 1, 28)[:, None]
    molecules._tipped(c, (1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * a + 3 * (1 - t) * t ** 2 * b + t ** 3 * q, colour, width=width)


class Mol:
    """Atoms with places, bonds with an order, what is written at an atom, and charges. A corner without a word is a carbon atom."""

    def __init__(self, at, bonds, said=None, rings=(), charge=None):
        self.at = {k: np.asarray(v, float) for k, v in at.items()}
        self.bonds = {}
        for b in bonds.split() if isinstance(bonds, str) else bonds:
            a, two, d = re.match(r"(.+?)([-=])(.+)", b).groups()
            self.bonds[frozenset((a, d))] = 2 if two == "=" else 1
        self.said, self.rings, self.charge = dict(said or {}), rings, dict(charge or {})

    def word(self, a):
        return self.said.get(a, a[0] if a[0] in "NO" else "")

    def copy(self, move=None, said=None, drop=(), add=None):
        """The same molecule with other places or words, without the atoms in drop, and with the bonds in add."""
        new = Mol({k: v for k, v in {**self.at, **(move or {})}.items() if k not in drop}, "", {**self.said, **(said or {})}, self.rings, self.charge)
        new.bonds = {k: v for k, v in self.bonds.items() if not set(k) & set(drop)}
        for (a, b), n in (add or {}).items():
            new.bonds[frozenset((a, b))] = n
        return new

    def order(self, a, b):
        return self.bonds.get(frozenset((a, b)), 0)

    def formula(self, drop=("C1'",)):
        """C, H, N, O and the charge. A bond that is cut by drop counts as a bond to H, as in the free base."""
        n = dict.fromkeys("CHNO", 0)
        for a in self.at:
            if a in drop:
                continue
            valence = sum(v for k, v in self.bonds.items() if a in k)
            said = self.word(a)
            if said:
                for e, k in re.findall(r"([A-Z])(\d*)", said):
                    n[e] += int(k or 1)
                h = sum(int(k or 1) for e, k in re.findall(r"([A-Z])(\d*)", said) if e == "H")
                want = {"C": 4, "N": 3, "O": 2}[said[0]] + (self.charge.get(a, 0) if said[0] != "C" else -abs(self.charge.get(a, 0)))
                if valence + h != want:
                    raise ValueError(f"{a} has {valence} bonds and {h} H, and wants {want}")
            else:
                n["C"] += 1
                n["H"] += 4 - valence - abs(self.charge.get(a, 0))
            n["H"] += sum(1 for k in self.bonds if a in k and set(k) & set(drop))
        return (*n.values(), sum(self.charge.values()))

    def push(self, arrows):
        """The state after the arrows. An arrow goes from ("lone", a) or ("bond", a, b) to ("bond", b, c) or ("atom", b), always by the atom that both share."""
        bonds, q = dict(self.bonds), dict(self.charge)

        def add(a, n):
            q[a] = q.get(a, 0) + n

        def tie(a, b):
            bonds[frozenset((a, b))] = bonds.get(frozenset((a, b)), 0) + 1

        for start, end in arrows:
            if start[0] == "bond":
                a, b = start[1:]
                if bonds.get(frozenset((a, b)), 0) < 1:
                    raise ValueError(f"no bond {a} {b}")
                bonds[frozenset((a, b))] -= 1
                (keep,) = [x for x in (a, b) if x in end[1:]]
                add(b if keep == a else a, 1)
                if end[0] == "bond":
                    (far,) = [x for x in end[1:] if x != keep]
                    tie(keep, far)
                    add(far, -1)
                else:
                    add(keep, -1)
            else:
                a = start[1]
                (far,) = [x for x in end[1:] if x != a]
                tie(a, far)
                add(a, 1)
                add(far, -1)
        new = self.copy()
        new.bonds, new.charge = {k: v for k, v in bonds.items() if v}, {k: v for k, v in q.items() if v}
        return new

    def draw(self, c, hot=(), fill=None, sugar=False, dashed=(), ink="ink", width=1.0, side=None, sign=None, hide=()):
        """hot has atoms, and bonds as pairs, that are drawn in red. fill colours the rings. sugar puts a pentagon at C1'. dashed are bonds that break."""
        side, sign = side or {}, sign or {}
        at, hot = self.at, {frozenset(h) if isinstance(h, tuple) else h for h in hot}
        rings = [[at[n] for n in r] for r in self.rings if all(n in at for n in r)]
        for r in rings if fill else ():
            c.polygon([tuple(p) for p in r], color=None, fill=fill, layer=BACK)
        for key, n in self.bonds.items():
            a, b = sorted(key)
            if a in hide or b in hide:
                continue
            p, q = at[a], at[b]
            u = (q - p) / np.linalg.norm(q - p)
            m = np.array([-u[1], u[0]])
            p, q = p + (ROOM if self.word(a) else 0) * u, q - (ROOM if self.word(b) else 0) * u
            colour = HOT if key in hot else ink
            thick = width * (1.7 if key in hot else 1.0)
            style = "dashed" if key in {frozenset(d) for d in dashed} else "solid"
            inside = [r for r, names in zip(rings, [r for r in self.rings if all(n in at for n in r)], strict=True) if a in names and b in names]
            if n == 1:
                c.segment(tuple(p), tuple(q), color=colour, width=thick, dash=style)
            elif inside:
                s = 1 if (np.mean(inside[0], axis=0) - p) @ m > 0 else -1
                c.segment(tuple(p), tuple(q), color=colour, width=thick)
                c.segment(tuple(p + 0.09 * s * m + 0.06 * u), tuple(q + 0.09 * s * m - 0.06 * u), color=colour, width=thick)
            else:
                for d in (-0.045, 0.045):
                    c.segment(tuple(p + d * m), tuple(q + d * m), color=colour, width=thick)
        for a, p in at.items():
            if a in hide:
                continue
            if self.word(a):
                near = [at[b] for k in self.bonds if a in k for b in k if b != a]
                right = p[0] >= np.mean(near, axis=0)[0] - 0.02 if near else True
                group(c, p, self.word(a), side.get(a, "right" if right else "left"), HOT if a in hot else None)
            if self.charge.get(a):
                d = sign.get(a, (0.02, 0.3))
                c.text((p[0] + d[0], p[1] + d[1]), {1: r"$\boldsymbol{+}$", -1: r"$\boldsymbol{-}$"}[self.charge[a]], color=HOT, gap=0)
        if sugar:
            sugar_ring(c, *at["C1'"], at.get("N9", at.get("N1")))

    def arrows(self, c, arrows, rises, ends=None):
        """The curved arrows with their rises. ends may shift a start or an end: {(k, 0): (dx, dy)}."""
        ends = ends or {}

        def place(e, other):
            if e[0] == "bond":
                return (self.at[e[1]] + self.at[e[2]]) / 2
            u = other - self.at[e[1]]
            return self.at[e[1]] + 0.2 * u / np.linalg.norm(u)

        for k, ((a, b), rise) in enumerate(zip(arrows, rises, strict=True)):
            mid = [(self.at[e[1]] + self.at[e[-1]]) / 2 for e in (a, b)]
            curve(c, place(a, mid[1]) + ends.get((k, 0), (0, 0)), place(b, mid[0]) + ends.get((k, 1), (0, 0)), rise)


def letter(name, place, drop=()):
    """A base as a molecule. place gives the page for a point of the frame of a pair."""
    m = Mol({k: place(p) for k, p in ATOMS[name].items()}, BONDS[name], SAID[name], (FIVE, SIX) if name in "AGO" else (SIX,))
    if m.formula() != (*FORMULA[name], 0):
        raise ValueError(f"{name} has the formula {m.formula()}")
    return m.copy(drop=drop) if drop else m


def turned(place, onto=(((1.94, 2.12), "O6"), ((-0.45, 2.45), "N7"), ((-2.48, 5.35), "C1'"))):
    """The place of 8-oxoguanine after half a turn about its bond to the sugar: the other face, laid on the places where T would sit."""
    here = np.array([ATOMS["O"][n] for _, n in onto]) * (1, -1)
    there = np.array([p for p, _ in onto])
    a, b = here - here.mean(0), there - there.mean(0)
    u, _, v = np.linalg.svd(a.T @ b)
    if np.linalg.det(u @ v) < 0:
        u[:, -1] *= -1
    turn = u @ v
    return lambda p: place((np.asarray(p, float) * (1, -1) - here.mean(0)) @ turn + there.mean(0))


def sugar_ring(c, x, y, towards=None, r=0.2, label=False):
    """The sugar as a pentagon with a corner at (x, y), away from the point `towards`."""
    d = math.pi / 2 if towards is None else math.atan2(y - towards[1], x - towards[0])
    m = (x + r * math.cos(d), y + r * math.sin(d))
    c.polygon([(m[0] + r * math.cos(d + math.pi + 2 * math.pi * k / 5), m[1] + r * math.sin(d + math.pi + 2 * math.pi * k / 5)) for k in range(5)], fill=SUGAR, color=BONE, width=0.9)
    return m


def hold(c, p, q, colour="#64748B", gaps=(0.28, 0.28)):
    """A hydrogen bond: a dotted line between two groups. gaps leave room for the letters at both ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    c.segment(tuple(p + gaps[0] * u), tuple(q - gaps[1] * u), color=colour, width=1.3, dash="dotted")


def number(c, x, y, n, colour="#374151", r=0.2):
    """The number of a step on a small square."""
    c.rounded_rect(x - r, y - r, x + r, y + r, 0.05, fill=colour, color=colour, width=0.8)
    c.text((x, y), rf"\textbf{{{n}}}", color="white", gap=0)


def block(x, y, size, gap=1.5, joined=("5", "6")):
    """Two T whose double bonds face each other; the ring of four carbons between them is closed, or open with
    joined=(). The atoms of the second T have a 'b'."""
    h = math.sqrt(3) / 2
    one = {"C6": (0, 0), "C5": (0, 1), "C4": (-h, 1.5), "N3": (-2 * h, 1), "C2": (-2 * h, 0), "N1": (-h, -0.5), "O4": (-h, 2.45), "O2": (-3 * h, -0.5), "C7": (0.24, 1.78), "C1'": (-h, -1.5)}
    at, bonds, said = {}, [], {}
    joined = [(f"C{n}", f"C{n}b") for n in joined]
    for s, sign in (("", 1), ("b", -1)):
        for k, (u, v) in one.items():
            at[k + s] = (x + size * (sign * u - sign * gap / 2), y + size * v)
        for b in ("N1-C2 C2=O2 C2-N3 N3-C4 C4=O4 C4-C5 C6-N1 C5-C7 C1'-N1 " + ("C5-C6" if joined else "C5=C6")).split():
            a, two, d = re.match(r"(.+?)([-=])(.+)", b).groups()
            bonds.append(f"{a}{s}{two}{d}{s}")
        said.update({"N3" + s: "NH", "C7" + s: "CH3"})
    bonds += [f"{a}-{b}" for a, b in joined]
    m = Mol(at, bonds, said, (SIX, tuple(n + "b" for n in SIX)))
    if len(joined) != 1 and m.formula(("C1'", "C1'b")) != (10, 12, 4, 4, 0):
        raise ValueError(f"two T have the formula {m.formula()}")
    return m


def comb(c, x, y, text, up=True, five="left", pitch=0.62, cut=(), ends=True, width=0.46, faded=(), red=()):
    """A strand that may be damaged. In text "_" is a sugar without its letter and "." a unit that is missing. cut has the units whose bond to the
    neighbour on their 5' side is broken; their phosphate stays with them. red puts a frame around letters. Gives the x of each unit."""
    s = -1 if five == "left" else 1
    xs = [x + k * pitch for k in range(len(text))]
    for k, a in enumerate(text):
        if a == ".":
            continue
        p = (xs[k] + s * pitch * (0.5 if k not in cut else 0.4), y)
        c.segment((xs[k], y), p, color=BONE, width=1.3)
        other = k + s
        if 0 <= other < len(text) and text[other] != "." and k not in cut:
            c.segment(p, (xs[other], y), color=BONE, width=1.3)
        phosphate(c, *p, r=0.09)
        if a != "_":
            base(c, xs[k], y, a, up, width, faded=k in faded)
        sugar(c, xs[k], y, 0.12)
        if k in red:
            d = 1 if up else -1
            low, high = sorted((y + d * 0.13, y + d * (0.24 + (0.72 if a in "AG" else 0.54))))
            c.rounded_rect(xs[k] - width / 2 - 0.05, low, xs[k] + width / 2 + 0.05, high, 0.05, color=HOT, width=1.6)
    if ends:
        left = xs[0] - (pitch / 2 if s < 0 else 0) - 0.16
        right = xs[-1] + (pitch / 2 if s > 0 else 0) + 0.16
        end(c, left, y, "5" if s < 0 else "3", "left")
        end(c, right, y, "3" if s < 0 else "5", "right")
    return xs


def tie(c, x0, x1, y, up=True):
    """The mark of a block of two letters: two red bars between them."""
    d = 1 if up else -1
    for v in (0.32, 0.5):
        c.segment((x0 + 0.1, y + d * v), (x1 - 0.1, y + d * v), color=HOT, width=2.4)


def tree(c, x, y, w, h, changed, rows=5, only_last=False):
    """A family tree of cells from one cell to 2^(rows-1). changed has the (row, place) of new changes; all daughters keep them. only_last leaves the
    upper rows without a colour. Gives the number of changed cells in the last row."""
    def at(g, k):
        return x + w * (k + 0.5) / 2 ** g, y + h * (1 - g / (rows - 1))
    red = set()
    for g in range(rows):
        for k in range(2 ** g):
            if (g, k) in changed or (g - 1, k // 2) in red:
                red.add((g, k))
            if g:
                c.segment(at(g - 1, k // 2), at(g, k), color=HOT if (g - 1, k // 2) in red and not only_last else "#94A3B8", width=1.0)
    for g in range(rows):
        for k in range(2 ** g):
            full = (g, k) in red and (not only_last or g == rows - 1)
            c.circle(at(g, k), 0.2, fill=HOT if full else "white", color="#7F1D1D" if full else "#475569", width=1.1)
            if only_last and g < rows - 1:
                c.text(at(g, k), "?", color="mutedtext", gap=0)
    return sum(1 for g, _ in red if g == rows - 1)


__all__ = ["ATOMS", "EDGES", "HOT", "PAIR", "Mol", "block", "comb", "tie", "curve", "frame", "group", "hold", "letter", "number", "sugar_ring", "tree", "turned", "words"]
