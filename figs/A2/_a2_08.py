"""Shared by the figures of A2, Chapter 8: the measured curves of the BMRB, spins solved with the full table of their states,
neighbours as coins, trees, dividers, small combs, and molecules with marks at their hydrogens.

    s = sheet(c, (0.7, 6, 1, 4), 2.45, 2.35, (2.42, 2.4, 2.38), 2)         a sheet whose axis has two decimals
    measured(c, s, 681)                                                    the measured curve of a record in this range
    lines = solved((0, 182), {(0, 1): 8})                                  the lines of two nuclei, places in hertz
    drawn(c, x_of_hertz, y0, height, lines)                                the curve of these lines
"""

import csv
import math
from pathlib import Path

import numpy as np
from _a2 import GREY, OUT, PROTON, RIGHT, STRUT, WRONG, cross, hook, page, sign, strip, tint
from _a2_spectra import Sheet

from chb.figlib import FULL, figure, molecules

WIDE = 13.46
UP, DOWN = "#6D28D9", "#4D7C0F"                    # a neighbour that adds, and one that takes away
BIG, SMALL = "#0F766E", "#BE123C"                  # the large step and the small one
AXIS = "shift of the proton in ppm"
DATA = Path(__file__).resolve().parents[2] / "data/A2/bmrb-combs/extract"


# ----------------------------------------------------------------------------------------------- measured
def points(record):
    """The measured points of a record as two arrays, shift and height, the largest shift first."""
    with open(DATA / f"curve-{record:06d}.csv", encoding="utf-8") as f:
        rows = sorted(((float(r["shift_ppm"]), float(r["height"])) for r in csv.DictReader(f)), reverse=True)
    return np.array([r[0] for r in rows]), np.array([r[1] for r in rows])


def places(record, high, low):
    """The lines that the record's own list has between two shifts."""
    with open(DATA / "lines.csv", encoding="utf-8") as f:
        return [float(r["shift_ppm"]) for r in csv.DictReader(f) if int(r["record"][4:]) == record and low <= float(r["shift_ppm"]) <= high]


def sheet(c, box, left, right, ticks=(), digits=2, axis=AXIS, gap=0.95):
    """A proton sheet whose numbers all have the same count of decimals."""
    s = Sheet(c, box, left, right, "proton", (), axis, PROTON, gap=gap, mark=False)
    for t in ticks:
        c.tick((s.x(t), box[2]), (0, 1), length=5)
        c.label((s.x(t), box[2]), f"{t:.{digits}f}", pos="below", size="footnotesize", gap=3.4, tick=True)
    return s


def measured(c, s, record, top=0.9, width=1.1, least=0.0):
    """The measured curve of a record between the two edges of the sheet s. Its tallest point there reaches `top`. Gives a function
    from a shift to the height of the nearest top on the sheet."""
    x, y = points(record)
    keep = (x <= s.left) & (x >= s.right)
    x, y = x[keep], y[keep]
    floor = min(y.min(), 0) if least is None else least
    y = (y - floor) / (y.max() - floor) * top
    c.path([(s.x(a), s.y(b)) for a, b in zip(x, y, strict=True)], color=PROTON, width=width)
    return lambda v: float(y[np.abs(x - v) < 0.0008].max())


# ----------------------------------------------------------------------------------------------- computed
def solved(shifts, steps):
    """The lines of up to four nuclei: pairs (place in Hz, height). shifts are in Hz, steps is {(i, j): J}. The table of all 2^n
    states is solved exactly, and the heights of all lines have the sum n."""
    n, half = len(shifts), {"x": np.array([[0, 1], [1, 0]]) / 2, "y": np.array([[0, -1j], [1j, 0]]) / 2, "z": np.diag([0.5, -0.5])}

    def spin(axis, k):
        out = np.eye(1)
        for i in range(n):
            out = np.kron(out, half[axis] if i == k else np.eye(2))
        return out

    table = sum(v * spin("z", k) for k, v in enumerate(shifts)).astype(complex)
    for (i, j), step in steps.items():
        table = table + step * sum(spin(a, i) @ spin(a, j) for a in "xyz")
    total = sum(spin("z", k) for k in range(n)).real.diagonal()
    table = table + np.diag(1e6 * total)                       # keeps states with different numbers of "up" apart
    energy, state = np.linalg.eigh(table)
    push = abs(state.conj().T @ sum(spin("x", k) for k in range(n)) @ state) ** 2
    found = {}
    for a in range(2 ** n):
        for b in range(2 ** n):
            gap = energy[b] - energy[a] - 1e6
            if abs(gap) < 1e5 and push[a, b] > 1e-6:
                at = round(gap, 3)
                found[at] = found.get(at, 0) + push[a, b]
    lines = sorted(found.items())
    scale = n / sum(h for _, h in lines)
    return [(at, h * scale) for at, h in lines]


def comb(middle, *steps):
    """The lines of the simple rule: steps are pairs (J, number of neighbours). The heights have the sum 1."""
    out = {0.0: 1.0}
    for j, n in steps:
        for _ in range(n):
            new = {}
            for at, h in out.items():
                for d in (-j / 2, j / 2):
                    new[round(at + d, 9)] = new.get(round(at + d, 9), 0) + h / 2
            out = new
    return [(middle + at, h) for at, h in sorted(out.items())]


def lorentz(lines, at, width=1.0):
    """The height at the places `at` of the sum of all lines, each `width` wide at half its height. A line with the height 1 is 1 high."""
    at = np.asarray(at, float)
    return sum(h * (width / 2) ** 2 / ((at - p) ** 2 + (width / 2) ** 2) for p, h in lines)


def drawn(c, x, y0, height, lines, low, high, width=1.0, most=None, colour=PROTON, line=1.1):
    """The curve of `lines` between two places. x turns a place into centimetres. `most` is the height that reaches `height`."""
    at = np.unique(np.concatenate([np.linspace(low, high, 500), *(np.linspace(p - 4 * width, p + 4 * width, 81) for p, _ in lines)]))
    at = at[(at >= low) & (at <= high)]
    y = lorentz(lines, at, width)
    most = most or y.max()
    c.path([(x(a), y0 + height * min(b / most, 1.0)) for a, b in zip(at, y, strict=True)], color=colour, width=line)
    return most


# ----------------------------------------------------------------------------------------------- signs
def neighbour(c, x, y, up=True, r=0.24, back=None):
    """A neighbour as a coin: up is an arrow up in violet, down is an arrow down in green."""
    ink = UP if up else DOWN
    c.circle((x, y), r, color=ink, fill=back or tint(ink, 0.82), width=1.2)
    d = 0.62 * r * (1 if up else -1)
    c.arrow((x, y - d), (x, y + d), color=ink, width=1.5)


def listener(c, x, y, r=0.24, colour=PROTON):
    """The nucleus whose signal we look at: an empty ring."""
    c.circle((x, y), r, color=colour, fill="white", width=2.4)


def dividers(c, x0, x1, y, high=1.5, colour="ink"):
    """A pair of dividers whose points stand at (x0, y) and (x1, y)."""
    m, t = (x0 + x1) / 2, y + high
    for a in (x0, x1):
        c.segment((a, y), (m, t), color=colour, width=1.6)
    c.circle((m, t), 0.13, color=colour, fill="white", width=1.4)
    c.segment((m, t + 0.13), (m, t + 0.4), color=colour, width=2.4)


def span(c, x0, x1, y, words, colour="ink", up=True, size="", gap=2):
    """A step: an arrow with two heads, and its words above or below it."""
    c.arrow((x0, y), (x1, y), color=colour, width=0.9, both=True)
    c.text(((x0 + x1) / 2, y), STRUT + words, pos="above" if up else "below", color=colour, gap=gap, **({"size": size} if size else {}))


def branches(c, x0, top, down, steps, unit, colours=(BIG, SMALL), names=(), width=1.2, stub=0.28):
    """A tree from one line at the top. steps are J in Hz, one for each neighbour, unit is centimetres for a hertz. Gives the places of
    the lines at the bottom with their heights, and the last y."""
    now, y = {0.0: 1.0}, top
    c.segment((x0, y), (x0, y - stub), color="ink", width=1.4)
    y -= stub
    for k, j in enumerate(steps):
        new, ink = {}, colours[k % len(colours)]
        for at, h in now.items():
            for d in (-j / 2, j / 2):
                c.segment((x0 + at * unit, y), (x0 + (at + d) * unit, y - down), color=ink, width=width)
                new[round(at + d, 6)] = new.get(round(at + d, 6), 0) + h / 2
        y -= down
        for at in new:
            c.segment((x0 + at * unit, y), (x0 + at * unit, y - stub), color="ink", width=1.4)
        y -= stub
        if k < len(names):
            c.text((x0 + max(new) * unit + 0.35, y + stub + down / 2), STRUT + names[k], pos="right", gap=0, color=ink)
        now = new
    return [(x0 + at * unit, h) for at, h in sorted(now.items())], y


def bars(c, x0, step, y0, heights, high, colour=PROTON, width=2.4):
    """A comb as bars: the first bar at x0, one bar in each step, the tallest `high` centimetres high."""
    for k, h in enumerate(heights):
        c.segment((x0 + k * step, y0), (x0 + k * step, y0 + high * h / max(heights)), color=colour, width=width)


def row(n):
    return [math.comb(n, k) for k in range(n + 1)]


# ----------------------------------------------------------------------------------------------- molecules
def draw(c, mol, x, y, bond=0.75, turn=0.0, **kw):
    """A skeletal formula with its middle at (x, y). mol is molecules.structure("structures/....yaml"). Gives the drawing."""
    if kw.get("h"):
        mol = mol.with_hydrogens(kw.pop("h"))
    xy = np.asarray(mol.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    return molecules.skeletal(c, mol, at=tuple(np.array([x, y]) + bond * (xy[0] - mid)), bond=bond, **kw)


def outward(d, mol, n):
    """The direction from atom n of a drawing into the widest gap between its bonds."""
    here, ways = np.asarray(d.atom(n), float), []
    for b in mol.bonds:
        if n - 1 in (b.a, b.b):
            v = np.asarray(d.atom((b.b if b.a == n - 1 else b.a) + 1), float) - here
            ways.append(math.atan2(v[1], v[0]))
    ways.sort()
    gap, w = max((((ways[(i + 1) % len(ways)] - w) % (2 * math.pi) or 2 * math.pi, w) for i, w in enumerate(ways)), key=lambda g: round(g[0], 6))
    return np.array([math.cos(w + gap / 2), math.sin(w + gap / 2)])


def ringed(c, d, n, r=0.42, colour=PROTON, shift=(0, 0)):
    """The ring round the marked group at atom n."""
    p = np.asarray(d.atom(n), float) + shift
    c.circle(tuple(p), r, color=colour, width=1.6)
    return p


def tag(c, x, y, word, colour=PROTON, r=0.24):
    """A round tag with a letter."""
    c.circle((x, y), r, color=colour, fill="white", width=1.0)
    c.text((x, y), STRUT + word, color=colour)


def ring(c, mol, x, y, bond, at, stub=0.5, colour="ink"):
    """A ring of benzene (structures/benzene.yaml) with words at its places. at is {place from 1 at the top, clockwise: (words, colour)}.
    Gives the middle of the words of each place."""
    d = draw(c, mol, x, y, bond)
    corners = sorted((np.asarray(d.atom(n), float) for n in range(1, 7)), key=lambda p: round((90 - math.degrees(math.atan2(p[1] - y, p[0] - x))) % 360, 3) % 360)
    out = {}
    for k, (words, ink) in at.items():
        p = corners[k - 1]
        u = (p - [x, y]) / np.linalg.norm(p - [x, y])
        c.segment(tuple(p), tuple(p + stub * u), color=ink, width=1.2)
        q = p + (stub + 0.24) * u
        c.text(tuple(q), STRUT + words, color=ink)
        out[k] = q
    return out


def projection(c, x, y, r, angle, front="ink", back=GREY, own=PROTON, other=UP, turn=0.0):
    """Two carbon atoms one behind the other. The hydrogen in front stands at the top, the marked one behind at `angle` degrees clockwise.
    Both are coloured, and the other bonds have no letters."""
    way = lambda a: np.array([math.sin(math.radians(a + turn)), math.cos(math.radians(a + turn))])
    o = np.array([x, y])
    for k in range(3):
        a, ink = angle + 120 * k, other if k == 0 else back
        c.segment(tuple(o + r * way(a)), tuple(o + 1.55 * r * way(a)), color=ink, width=2.0 if k == 0 else 1.1)
    c.circle((x, y), r, color="ink", fill="white", width=1.2)
    for k in range(3):
        a, ink = 120 * k, own if k == 0 else back
        c.segment((x, y), tuple(o + 1.55 * r * way(a)), color=ink, width=2.0 if k == 0 else 1.1)
    p, q = o + (1.55 * r + 0.22) * way(0), o + (1.55 * r + 0.22) * way(angle)
    if abs(angle) > 12:
        c.text(tuple(p), STRUT + "H", color=own)
        c.text(tuple(q), STRUT + "H", color=other)
    return p, q


def karplus(angle, a=7.76, b=-1.10, k=1.40):
    """eq:cpl-karplus with the numbers of the chapter, in hertz."""
    u = math.cos(math.radians(angle))
    return a * u * u + b * u + k


__all__ = ["AXIS", "BIG", "DOWN", "FULL", "GREY", "OUT", "PROTON", "RIGHT", "SMALL", "STRUT", "UP", "WIDE", "WRONG", "Sheet", "bars", "branches",
           "comb", "cross", "dividers", "draw", "drawn", "figure", "hook", "karplus", "listener", "lorentz", "math", "measured", "molecules",
           "neighbour", "np", "outward", "page", "places", "points", "projection", "ring", "ringed", "row", "sheet", "sign", "solved", "span",
           "strip", "tag", "tint"]
