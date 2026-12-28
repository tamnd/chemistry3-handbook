"""Shared by the figures of Q2, Chapter 7: chains of carbon from their turns, the shapes of alanine, the shares, and the small parts of a page.

The numbers come from data/Q2/butane-turn and data/Q2/alanine-shapes. The page, the graphs and the balls and sticks are those of _q2_09.py. The colours are those of
Chapter 9: a force field orange, GFN2-xTB teal, a hybrid functional blue, MP2 red, a measured value black.
"""

from _q2_09 import (
    BACK,
    BUTANE_MEASURED,
    EXACT,
    FIELD,
    FILL,
    FULL,
    GREY,
    HARTREE,
    HYBRID,
    MARK,
    MEASURED,
    SMALL,
    WARN,
    XTB,
    R,
    arrow,
    computed,
    cos,
    dist,
    exp,
    graph,
    log,
    measured,
    molecule,
    np,
    page,
    pi,
    radians,
    record,
    rect,
    rows,
    sin,
    sqrt,
    through,
    tint,
    turned,
)
from _q2_09 import words as _words

from chb.figlib import figure

INK = "#111827"
T0 = 298.15
SIGN = {"a": 180.0, "+": 60.0, "−": -60.0}


def data(folder, name):
    return rows(f"Q2/{folder}/extract/{name}.csv")


# ---------------------------------------------------------------------------------------------- shapes
def chain(turns, bond=1.53, angle=109.5):
    """The carbon atoms of a chain with fixed bonds and angles, in angstroms. turns has one angle in degrees, or one of a, + and −, for each inner bond."""
    p = [np.array([0.0, 0.0, 0.0]), np.array([bond, 0.0, 0.0])]
    p.append(p[1] + bond * np.array([-cos(radians(angle)), sin(radians(angle)), 0.0]))
    for t in turns:
        t = radians(SIGN.get(t, t) if isinstance(t, str) else t)
        a, b, d = p[-3:]
        u = (d - b) / np.linalg.norm(d - b)
        n = np.cross(b - a, u)
        n /= np.linalg.norm(n)
        m = np.cross(n, u)
        g = radians(180 - angle)
        p.append(d + bond * (cos(g) * u + sin(g) * (cos(t) * m + sin(t) * n)))
    return [("C", tuple(float(v) for v in q)) for q in p]


def far(turns):
    """The way from the first carbon to the last one."""
    c = chain(turns)
    return dist(c[0][1], c[-1][1])


assert [round(far(t), 2) for t in ("a", "+", "++", "+−", "aa")] == [3.85, 2.93, 3.53, 2.5, 5.0], [round(far(t), 2) for t in ("a", "+", "++", "+−", "aa")]


def alanine(shape, level="GFN2-xTB"):
    """The atoms of a shape of alanine: (symbol, place in angstroms)."""
    out = [(r["atom"], tuple(float(r[f"{k}_angstrom"]) for k in "xyz")) for r in data("alanine-shapes", "shapes") if r["level"] == level and r["shape"] == str(shape)]
    assert len(out) == 13, (shape, level)
    return out


def constants(atoms):
    """The three rotational constants in MHz, the largest first, from the moments of inertia."""
    m = np.array([{"H": 1.00782503, "C": 12.0, "N": 14.0030740, "O": 15.9949146}[a] for a, _ in atoms])
    x = np.array([p for _, p in atoms])
    x = x - m @ x / m.sum()
    return [505379.0 / v for v in np.linalg.eigvalsh(sum(w * ((q @ q) * np.eye(3) - np.outer(q, q)) for w, q in zip(m, x)))]


assert [round(v, 1) for v in constants(alanine(4))] == [5109.4, 3147.4, 2274.9]


def of_collection(shape):
    """The atoms of one of the eighteen shapes of the alkanes."""
    return [(r["atom"], tuple(float(r[f"{k}_angstrom"]) for k in "xyz")) for r in data("butane-turn", "chains") if r["shape"] == shape]


CHEAP = {int(r["shape"]): (float(r["MMFF94_kJ_mol"]), HARTREE * float(r["GFN2_Eh"]), HARTREE * float(r["GFN2_G298_Eh"])) for r in data("alanine-shapes", "cheap")}
_low = [min(v[k] for v in CHEAP.values()) for k in range(3)]
CHEAP = {s: tuple(v[k] - _low[k] for k in range(3)) for s, v in CHEAP.items()}          # MMFF94, GFN2-xTB, GFN2-xTB as a Gibbs energy, all in kJ/mol


def held(kind):
    """The curve of butane from -180 to 180 degrees by MMFF94 or GFN2, above the anti shape."""
    f = 1.0 if kind == "MMFF94" else HARTREE
    col = "MMFF94_kJ_mol" if kind == "MMFF94" else "GFN2_Eh"
    e = {int(r["held_deg"]): f * float(r[col]) for r in data("butane-turn", "cheap") if r["held_deg"].isdigit()}
    return sorted((s * a, v - e[180]) for a, v in e.items() for s in ((1, -1) if a % 180 else (1,)))


def fitted(a):
    """The curve that was fitted to measurements in the gas, in kJ/mol above the anti shape."""
    x = radians(a - 180)
    return sum(0.01196266 * v / 2 * (1 - cos((k + 1) * x)) for k, v in enumerate((242, 43, 1146, 40, -6, -36)))


HOLDS = {1: ((12, 0),), 2: ((12, 0),), 3: ((6, 5), (7, 5)), 4: ((6, 4), (7, 4)), 5: ((6, 5),), 7: ((7, 5),), 8: ((6, 4),), 9: ((6, 5), (7, 5)), 10: ((6, 4), (7, 4))}


def with_bonds(c, shape, at, scale=0.72, turn=-15, tilt=-15, size=1.0, color="#1D4ED8", width=1.2, ends=(1, 3, 0)):
    """A shape of alanine, with the hydrogen of N-H or O-H and the atom that holds it joined by a dashed line. The nitrogen stands up, and the acid group is on the right."""
    atoms = turned(alanine(shape), *ends)
    spots = molecule(c, atoms, at, scale=scale, turn=turn, tilt=tilt, size=size)
    for h, x in HOLDS.get(shape, ()):
        p, q = np.array(spots[h]), np.array(spots[x])
        u = (q - p) / np.linalg.norm(q - p)
        c.segment(tuple(p + u * 0.2 * scale / 0.72), tuple(q - u * 0.27 * scale / 0.72), color=color, width=width, dash="dashed")
    return spots


# ---------------------------------------------------------------------------------------------- shares
def shares(shapes, t=T0):
    """The shares of (copies, energy in kJ/mol)."""
    w = [g * exp(-e / (R * t)) for g, e in shapes]
    return [v / sum(w) for v in w]


assert round(100 * shares([(1, 0), (2, 2.76)])[0], 1) == 60.4


# ---------------------------------------------------------------------------------------------- the page
def words(c, x, y, s, **kw):
    """One line of words. The strut keeps the words of a row on one line."""
    _words(c, x, y, r"\strut " + s, **kw)


def lines(c, x, y, *ws, step=0.42, **kw):
    for i, w in enumerate(ws):
        words(c, x, y - i * step, w, **kw)


def box(c, x0, y0, x1, y1, *ws, color=INK, k=0.9, step=0.42, **kw):
    """A tinted box with lines of words in its middle."""
    rect(c, x0, y0, x1, y1, color=color, fill=color, k=k, width=0.9)
    lines(c, (x0 + x1) / 2, (y0 + y1) / 2 + step * (len(ws) - 1) / 2, *ws, step=step, **kw)


def frame(c, x0, y0, x1, y1, color="#D1D5DB", fill=None, width=0.8):
    rect(c, x0, y0, x1, y1, color=color, fill=fill, k=0.95, width=width)


def spread(ys, gap):
    """Heights for labels: near the given ones, and no two closer than gap."""
    order = sorted(range(len(ys)), key=lambda i: ys[i])
    out = [ys[i] for i in order]
    for _ in range(400):
        for i in range(len(out) - 1):
            miss = gap - (out[i + 1] - out[i])
            if miss > 1e-9:
                out[i] -= miss / 2
                out[i + 1] += miss / 2
    back = [0.0] * len(ys)
    for k, i in enumerate(order):
        back[i] = out[k]
    return back


def dashes(c, p, q, color=GREY, width=0.9, **kw):
    c.segment(p, q, color=color, width=width, dash="dashed", **kw)


def triangle(c, p, color=INK, r=0.12):
    x, y = p
    c.path([(x - r, y - 0.7 * r), (x + r, y - 0.7 * r), (x, y + r)], closed=True, color=color, fill="white", width=1.0, layer=MARK)


def num(v, digits=1, sign=False):
    v += 1e-9 if v >= 0 else -1e-9
    return (f"{v:+.{digits}f}" if sign else f"{v:.{digits}f}").replace("-", "−")


def flat(atoms, i, j, k):
    """The atoms so that i and j lie in the plane of the page, i on the left, and k above their line."""
    return turned(atoms, i, j, k, "x")


__all__ = [
    "BACK",
    "BUTANE_MEASURED",
    "CHEAP",
    "EXACT",
    "FIELD",
    "FILL",
    "FULL",
    "GREY",
    "HARTREE",
    "HYBRID",
    "INK",
    "MARK",
    "MEASURED",
    "SMALL",
    "T0",
    "WARN",
    "XTB",
    "R",
    "alanine",
    "arrow",
    "box",
    "chain",
    "computed",
    "constants",
    "cos",
    "dashes",
    "data",
    "dist",
    "exp",
    "far",
    "figure",
    "fitted",
    "flat",
    "frame",
    "graph",
    "held",
    "lines",
    "log",
    "measured",
    "molecule",
    "np",
    "num",
    "of_collection",
    "page",
    "pi",
    "radians",
    "record",
    "rect",
    "rows",
    "shares",
    "sin",
    "spread",
    "sqrt",
    "through",
    "tint",
    "triangle",
    "turned",
    "with_bonds",
    "words",
]
