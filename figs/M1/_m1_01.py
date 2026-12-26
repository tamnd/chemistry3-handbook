"""Shared by the figures of M1, Chapter 1: bowls with pieces that float as deep as their density says, chains written as zigzag lines with a
window or with brackets, the triangle with its number, and small drawings of packages."""

import math

import numpy as np
from _m1 import GREY, LOOSE, ONE, RIGHT, THREE, TWO, WRONG, brackets, cross, hook, page, tint
from _m1_04 import coil, lines, panel, shape, words
from _m1_numbers import DENSITY, UNIT, mass

from chb import molecule as mole
from chb.figlib import BACK, MARK, molecules
from chb.figlib.tikz import FILL, Canvas

R3 = math.sqrt(3) / 2
WATER, BRINE = "#2F7FB8", "#5B6FB5"
TAP, SALT = 0.998, 1.148                                  # g/cm3 at 20 degrees Celsius; 100 g of salt in 400 mL of water
PIECES = {"milk bottle": 0.96, "soft lid": 0.92, "yoghurt cup": 0.90, "clear cup": 1.05, "drink bottle": 1.38, "blister pack": 1.40}


def group(rho):
    """The colour of a density: blue floats in both liquids, ochre only in salt water, green never."""
    return ONE if rho < TAP else TWO if rho < SALT else THREE


# ------------------------------------------------------------------------------------------ bowls
def bowl(c, x, y, wide=5.6, high=2.6, colour=WATER, full=0.78, k=0.82):
    """A bowl in section with the middle of its bottom at (x, y). Gives the height of the liquid and half(z), half of its width at a height."""
    def half(z):
        t = max(0.0, min(1.0, (z - y) / high))
        return wide / 2 * (0.60 + 0.40 * math.sqrt(1 - (1 - t) ** 2))
    zs = np.linspace(0, 1, 25) ** 1.6 * high + y
    top = y + full * high
    wet = [z for z in zs if z < top] + [top]
    c.polygon([(x - half(z), z) for z in reversed(wet)] + [(x + half(z), z) for z in wet], fill=tint(colour, k), color=None, layer=BACK)
    c.segment((x - half(top), top), (x + half(top), top), color=colour, width=0.9)
    for s in (-1, 1):
        c.path([(x, y), *((x + s * half(z), z) for z in zs)], color="ink", width=1.6)
    return top, half


def slab(c, x, y, wide, high, colour, angle=0.0, letter="", k=0.35):
    """A flat piece of plastic with its middle at (x, y)."""
    a = math.radians(angle)
    pts = [(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a))
           for u, v in ((-wide / 2, -high / 2), (wide / 2, -high / 2), (wide / 2, high / 2), (-wide / 2, high / 2))]
    c.polygon(pts, fill=tint(colour, k), color=colour, width=1.0)
    if letter:
        words(c, x, y, letter, "white" if k < 0.3 else "ink")


def floats(top, rho, liquid, high):
    """The height of the middle of a slab that floats with its flat side down: the share rho/liquid of it is under the surface."""
    if rho >= liquid:
        raise ValueError(f"{rho} does not float in {liquid}")
    return top + high / 2 - high * rho / liquid


# ------------------------------------------------------------------------------------------ chains with open ends
SIDE = {"C": "", "O": "", "N": "", "CO": "=O", "CM": "C", "C2M": "CC", "CCl": "Cl", "CF2": "FF", "CPh": "P", "CPhM": "Q", "CD": ""}


def _smiles(tokens, up):
    """The SMILES with atom maps, the places and the numbers of the atoms of each token. The first and the last token are the open bonds."""
    smiles, xy, groups, n, x, y, low = "", {}, [], 0, 0.0, 0.0, not up
    for k, t in enumerate(tokens):
        n += 1
        out = -1 if low else 1
        if t == "P":
            r = [n + j for j in range(6)]
            a = math.radians(-30 if low else 30)              # the axis of the ring goes on in the direction of the bond before it
            u = np.array([math.cos(a), math.sin(a)])
            v = np.array([-u[1], u[0]])
            p = np.array([x, y])
            place = [p, p + 0.5 * u + R3 * v, p + 1.5 * u + R3 * v, p + 2 * u, p + 1.5 * u - R3 * v, p + 0.5 * u - R3 * v]
            xy.update({m: tuple(q) for m, q in zip(r, place, strict=True)})
            smiles += f"[C:{r[0]}]1=[CH:{r[1]}][CH:{r[2]}]=[C:{r[3]}]([CH:{r[4]}]=[CH:{r[5]}]1)"
            groups.append(r)
            n += 5
            x, y = place[3] + u
            continue
        xy[n], own, side = (x, y), [n], SIDE[t]
        end = k in (0, len(tokens) - 1)
        if t == "C":
            smiles += f"[CH3:{n}]" if end else f"[CH2:{n}]"
        elif t == "O":
            smiles += f"[O:{n}]"
        elif t == "N":
            smiles += f"[NH:{n}]"
        else:
            two = len(side) == 2 and side != "=O" and side != "Cl"
            h = 0 if two or side == "=O" else 1
            smiles += f"[C{'H' if h else ''}:{n}]"
            if side in ("P", "Q"):
                r = [n + 1 + j for j in range(6)]
                p = np.array([x, y + out])
                u, v = np.array([0.0, out]), np.array([1.0, 0.0])
                place = [p, p + 0.5 * u + R3 * v, p + 1.5 * u + R3 * v, p + 2 * u, p + 1.5 * u - R3 * v, p + 0.5 * u - R3 * v]
                xy.update({m: tuple(q) for m, q in zip(r, place, strict=True)})
                far = f"[CH:{r[3]}]"
                if side == "Q":
                    far = f"[C:{r[3]}]([CH3:{n + 7}])"
                    xy[n + 7] = tuple(p + 3 * u)
                smiles += f"([C:{r[0]}]2=[CH:{r[1]}][CH:{r[2]}]={far}[CH:{r[4]}]=[CH:{r[5]}]2)"
                own += r + ([n + 7] if side == "Q" else [])
            elif two:
                atom = "CH3" if side == "CC" else "F"
                for j, s in enumerate((-1, 1)):
                    xy[n + 1 + j] = (x + s * math.sin(math.radians(32)), y + out * math.cos(math.radians(32)))
                    smiles += f"([{atom}:{n + 1 + j}])"
                    own.append(n + 1 + j)
            else:
                atom = {"=O": "=[O", "C": "[CH3", "Cl": "[Cl"}[side]
                xy[n + 1] = (x, y + out)
                smiles += f"({atom}:{n + 1}])"
                own.append(n + 1)
            n += len(own) - 1
        groups.append(own)
        x, y, low = x + R3, y + (0.5 if low else -0.5), not low
    return smiles, xy, groups


class Strip:
    """A piece of a chain with an open bond at each end. at(token, k) is the place of atom k of a token, and cut(i) the middle of the bond
    before the token i, where a bracket may stand."""

    def __init__(self, c, tokens, x, y, bond=0.6, up=True, turn=0.0, centre=False, **kw):
        smiles, xy, groups = _smiles(["C", *tokens, "C"], up)
        mol = mole.read(smiles)
        if turn == "level":                                # the two open ends stand at one height
            (u0, v0), (u1, v1) = xy[1], xy[groups[-1][0]]
            turn = -math.degrees(math.atan2(v1 - v0, u1 - u0))
        a = math.radians(turn)
        spin = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        mol.xy = [tuple(spin @ np.asarray(xy[m.map])) for m in mol.atoms]
        index = {m.map: i for i, m in enumerate(mol.atoms)}
        self.groups = [[index[k] for k in g] for g in groups]
        letters = kw.pop("letters", ())
        if letters == "all":
            letters = [i + 1 for g in self.groups[1:-1] for i in g]
        start = np.array([x, y], float) + bond * np.asarray(mol.xy[0], float)
        if centre:
            q = np.array(mol.xy) * bond
            start = np.array([x, y], float) - (q.min(axis=0) + q.max(axis=0)) / 2 + q[0]
        self.d = molecules.skeletal(c, mol, at=tuple(start), bond=bond, letters=letters, **kw)
        self.c, self.bond, self.box = c, bond, self.d.box

    def at(self, t, k=0):
        return self.d.at[self.groups[t + 1][k]]

    def tail(self, t):
        """The atom of the token t from which the chain goes on: the far side of a ring, or the atom itself."""
        g = self.groups[t + 1]
        return self.d.at[g[3]] if len(g) == 6 else self.d.at[g[0]]

    def cut(self, i, part=0.5):
        a, b = self.tail(i - 1), self.at(i)
        return a + part * (b - a)

    def height(self, i, j, pad=0.2):
        ys = [self.d.at[k][1] for g in self.groups[i + 1:j + 1] for k in g]
        return min(ys) - pad, max(ys) + pad

    def window(self, i, j, colour=ONE, pad=0.32, k=0.88, line=True, dash="solid", part=0.5):
        """A tinted window round the tokens i to j - 1."""
        y0, y1 = self.height(i, j, pad)
        a, b = self.cut(i, part)[0], self.cut(j, part)[0]
        self.c.rounded_rect(a, y0, b, y1, 0.08, fill=tint(colour, k), color=colour if line else None, width=1.2, layer=FILL, dash=dash)
        return a, y0, b, y1

    def bracket(self, i, j, n="n", pad=0.3, part=0.5, **kw):
        """Brackets round the tokens i to j - 1. Round the whole strip they keep clear of its side groups, and the open bonds get longer."""
        y0, y1 = self.height(i, j, pad)
        a, b = self.cut(i, part)[0], self.cut(j, part)[0]
        self.ends = [self.at(-1), self.at(len(self.groups) - 2)]
        if i == 0 and j == len(self.groups) - 2:
            xs = [self.d.at[k][0] for g in self.groups[1:-1] for k in g]
            a, b = min(a, min(xs) - 0.24), max(b, max(xs) + 0.24)
            for k, (x, near) in enumerate(((a, self.at(0)), (b, self.tail(j - 1)))):
                p = self.ends[k]
                more = (p[0] - x if k == 0 else x - p[0]) + 0.3
                if more > 0:
                    q = p + (p - near) / abs(p[0] - near[0]) * more
                    self.c.segment(tuple(p), tuple(q), color="ink", width=0.8)
                    self.ends[k] = q
            y0 = min(y0, float(self.ends[1][1]) - 0.35)          # the letter n stays clear of the open bond
        brackets(self.c, a, y0, b, y1, n, **kw)
        return a, y0, b, y1


def bracketed(c, tokens, x, y, bond=0.6, n="n", up=True, pad=0.3, **kw):
    """One unit with its middle at (x, y) between two brackets."""
    s = Strip(c, tokens, x, y, bond, up, centre=True, **kw)
    s.bracket(0, len(tokens), n, pad)
    return s


PE, PP, PVC, PS = ["C", "C"], ["C", "CM"], ["C", "CCl"], ["C", "CPh"]
PET, PC = ["O", "C", "C", "O", "CO", "P", "CO"], ["O", "P", "C2M", "P", "O", "CO"]
LEAN = -math.degrees(math.atan2(1.5, 9 * R3))             # a chain of PET climbs by one bond and a half in each unit; this turn makes it level


def strand(c, x, y, long, angle=0.0, seed=1, wave=0.05, colour="ink", width=1.0, draw=True):
    """A chain seen from far: a line of the given length that starts at (x, y) and wavers a little round its direction."""
    dice = np.random.default_rng(seed)
    u = np.linspace(0, long, 40)
    v = sum(wave / k * np.sin(2 * math.pi * (k * u / 2.2 + dice.random())) for k in (1, 2, 3))
    a = math.radians(angle)
    pts = [(x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a)) for p, q in zip(u, v - v[0], strict=True)]
    if draw:
        c.path(pts, color=colour, width=width)
    return pts


# ------------------------------------------------------------------------------------------ the triangle
def triangle(c, x, y, r=0.7, number="", arrows=False, colour="ink", width=2.0, below=""):
    """The sign of a code round (x, y): full lines as since 2013, or the three arrows of before."""
    p = [np.array([x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))]) for a in (90, 210, 330)]
    if not arrows:
        c.polygon(p, color=colour, width=width)
    else:
        for k in range(3):
            a, b, z = p[k], p[(k + 1) % 3], p[(k + 2) % 3]
            way, back = (b - a) / np.linalg.norm(b - a), (z - a) / np.linalg.norm(z - a)
            c.path([a + 0.27 * r * back, a + 0.10 * r * (back + way), a + 0.27 * r * way], color=colour, width=width)
            c.arrow(a + 0.27 * r * way, b - 0.45 * r * way, color=colour, width=width)
    if number:
        words(c, x, y - 0.04 * r, str(number), colour)
    if below:
        words(c, x, y - 0.5 * r - 0.35, below, colour)


# ------------------------------------------------------------------------------------------ things
def put(c, pts, x, y, s=1.0, **kw):
    kw.setdefault("color", "ink")
    kw.setdefault("width", 1.0)
    return c.polygon([(x + s * u, y + s * v) for u, v in pts], **kw)


def bottle(c, x, y, s=1.0, cap="#4C86C6", body="#BFE0EC"):
    """A drink bottle that stands at (x, y), 2.6 s high."""
    half = [(0.42, 0), (0.46, 0.1), (0.46, 0.62), (0.40, 0.72), (0.46, 0.82), (0.46, 1.45), (0.36, 1.85), (0.17, 2.15), (0.17, 2.3)]
    put(c, half + [(-u, v) for u, v in reversed(half)], x, y, s, fill=tint(body, 0.45))
    c.segment((x - 0.4 * s, y + 0.72 * s), (x + 0.4 * s, y + 0.72 * s), color="muted", width=0.6)
    if cap:
        put(c, [(-0.21, 2.32), (0.21, 2.32), (0.21, 2.6), (-0.21, 2.6)], x, y, s, fill=tint(cap, 0.2))


def cap(c, x, y, s=1.0, colour="#4C86C6"):
    """A cap that lies at (x, y) with its ridges."""
    put(c, [(-0.42, 0), (0.42, 0), (0.42, 0.42), (0.36, 0.5), (-0.36, 0.5), (-0.42, 0.42)], x, y, s, fill=tint(colour, 0.2))
    for u in np.linspace(-0.33, 0.33, 7):
        c.segment((x + s * u, y + 0.05 * s), (x + s * u, y + 0.4 * s), color="white", width=0.8)


def jacket(c, x, y, s=1.0, colour="#B08A4A"):
    """A fleece jacket that lies flat, with the middle of its hem at (x, y), 2.2 s high."""
    half = [(0.62, 0), (0.62, 1.15), (0.92, 0.35), (1.25, 0.5), (0.95, 1.75), (0.6, 2.05), (0.27, 2.2)]
    put(c, half + [(-u, v) for u, v in reversed(half)], x, y, s, fill=tint(colour, 0.55))
    c.segment((x, y), (x, y + 2.05 * s), color="ink", width=0.8)
    put(c, [(-0.27, 2.2), (0.27, 2.2), (0.2, 2.0), (-0.2, 2.0)], x, y, s, fill=tint(colour, 0.25))
    for i in range(7):
        for j in range(3):
            for g in (-1, 1):
                u, v = g * (0.14 + 0.17 * j), 0.15 + 0.26 * i + 0.06 * (j % 2)
                c.arc((x + s * u, y + s * v), 0.05 * s, 20, 200, n=8, color=colour, width=0.6)


def bag(c, x, y, s=1.0, colour="#8FA3B5"):
    """A bag with two handles that stands at (x, y), 2 s high."""
    put(c, [(-0.6, 0), (0.6, 0), (0.66, 1.3), (0.62, 2.0), (0.4, 2.0), (0.34, 1.5), (-0.34, 1.5), (-0.4, 2.0), (-0.62, 2.0), (-0.66, 1.3)], x, y, s, fill=tint(colour, 0.7))
    for u in (-0.3, 0.05, 0.36):
        c.path([(x + s * u, y + 0.15 * s), (x + s * (u + 0.05), y + 0.6 * s), (x + s * (u - 0.03), y + 1.15 * s)], color=colour, width=0.6)


def bucket(c, x, y, s=1.0, colour="#4C86C6"):
    put(c, [(-0.5, 0), (0.5, 0), (0.68, 1.35), (-0.68, 1.35)], x, y, s, fill=tint(colour, 0.5))
    c.segment((x - 0.72 * s, y + 1.35 * s), (x + 0.72 * s, y + 1.35 * s), color="ink", width=1.8)
    c.arc((x, y + 1.3 * s), 0.68 * s, 10, 170, n=30, color="ink", width=0.8)


def cup(c, x, y, s=1.0, foam=False):
    """A cup that stands at (x, y), 1.4 s high: clear with thin walls, or of foam with thick ones."""
    if foam:
        put(c, [(-0.42, 0), (0.42, 0), (0.6, 1.4), (-0.6, 1.4)], x, y, s, fill="#F4F4F2")
        for i in range(6):
            for j in range(5 + i // 3):
                w = 0.36 + 0.028 * i
                u = -w + 2 * w * (j + 0.5 * (i % 2)) / (4.5 + i // 3)
                if abs(u) < w:
                    c.circle((x + s * u, y + s * (0.15 + 0.21 * i)), 0.075 * s, n=16, color="muted", width=0.5)
        c.segment((x - 0.66 * s, y + 1.4 * s), (x + 0.66 * s, y + 1.4 * s), color="ink", width=2.0)
        return
    put(c, [(-0.42, 0), (0.42, 0), (0.6, 1.4), (-0.6, 1.4)], x, y, s, fill=tint("#BFE0EC", 0.7))
    put(c, [(-0.36, 0.08), (0.36, 0.08), (0.53, 1.4), (-0.53, 1.4)], x, y, s, color="muted", width=0.5)
    c.segment((x + 0.3 * s, y + 0.25 * s), (x + 0.42 * s, y + 1.15 * s), color="white", width=2.0)


def coil_of_rope(c, x, y, s=1.0, colour="#4C86C6"):
    """A rope in rings with its middle at (x, y), and one end that hangs out."""
    for k in range(4):
        r = s * (0.95 - 0.16 * k)
        c.path([(x + r * math.cos(t), y + 0.72 * r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], color=colour, width=3.2)
        for t in np.linspace(0, 2 * math.pi, 30, endpoint=False):
            c.segment((x + r * 0.96 * math.cos(t), y + 0.69 * r * math.sin(t)), (x + r * 1.04 * math.cos(t + 0.08), y + 0.75 * r * math.sin(t + 0.08)), color="white", width=0.5)
    c.path([(x + 0.8 * s, y - 0.35 * s), (x + 1.1 * s, y - 0.7 * s), (x + 1.35 * s, y - 0.65 * s)], color=colour, width=3.2)


def things(c, name, x, y, s=1.0):
    {"bottle": bottle, "cap": cap, "jacket": jacket, "bag": bag, "bucket": bucket, "clear cup": cup, "foam cup": lambda *a: cup(*a, foam=True)}[name](c, x, y, s)


assert [round(mass(k), 2) for k in ("PE", "PP", "PVC", "PS", "PET", "PC")] == [28.05, 42.08, 62.5, 104.15, 192.17, 254.28]
assert UNIT["PET"] == {"C": 10, "H": 8, "O": 4} and DENSITY["PS"][1] == 1.05

__all__ = ["BACK", "BRINE", "Canvas", "DENSITY", "FILL", "GREY", "LEAN", "LOOSE", "MARK", "ONE", "PC", "PE", "PET", "PIECES", "PP", "PS", "PVC", "R3", "RIGHT", "SALT", "Strip", "TAP",
           "THREE", "TWO", "WATER", "WRONG", "bag", "bottle", "bowl", "bracketed", "brackets", "bucket", "cap", "coil", "coil_of_rope", "cross", "cup", "floats", "group", "hook", "jacket", "lines",
           "mass", "page", "panel", "put", "shape", "slab", "strand", "things", "tint", "triangle", "words"]
