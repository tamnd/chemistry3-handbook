"""Shared by the figures of A3, Chapter 5: quinine and its numbers, a photon, a cell seen from above, a bottle, the levels of a glow,
and a map of a glow.

The canvas is in centimetres (_a3.page). Light that goes in is violet, the glow is blue, what disturbs is orange. Quinine has the
measured numbers of the report velapoldi1980. An `assert` compares each number that the text prints with the one that is drawn.
"""

from math import atan2, cos, exp, hypot, log, log10, pi, sin, sqrt

from _a3 import ANALYTE, DISTURB, GREY, RIGHT, STRUT, WRONG, cross, hook, page, tint

from chb.figlib import FULL
from chb.figlib import physics as pl
from chb.figlib.tikz import BACK, FILL, MARK

NARROW = round(0.9 * FULL, 2)
IN, GLOW, HEAT, GLASS, LAMP = "#7C3AED", ANALYTE, "#BE123C", "#64748B", "#A16207"
SMALL = "footnotesize"

# ---------------------------------------------------------------------------------------------- quinine in acid
MOLAR, EPS, YIELD, LIFE = 324.42, 5405.0, 0.546, 19.0          # g/mol, L/(mol cm) at 347.5 nm, photons out for each in, ns
PER_MG = EPS / (1000 * MOLAR)                                  # absorbance of 1 mg/L in 1 cm
_OUT = (.005, .012, .028, .057, .103, .170, .257, .359, .471, .586, .694, .792, .874, .940, .984, .999, .997, .982, .947, .897, .838, .782,
        .719, .657, .595, .541, .486, .434, .386, .342, .302, .264, .231, .201, .175, .153, .132, .116, .101, .088, .076, .065, .057, .050,
        .043, .037, .032, .028, .024, .021, .018, .016, .014, .011, .010, .009, .008, .007, .006, .005, .004)
OUT = [(375 + 5 * i, y) for i, y in enumerate(_OUT)]           # the light that comes out, energy for each nm, highest = 1
FOUR = [(250, 77.85), (317.5, 11.45), (347.5, 14.20), (365, 9.25)]                     # how well light goes in: measured
_IN = [(228, 38), (238, 58), *FOUR[:1], (262, 60), (275, 25), (288, 8), (300, 7.6), *FOUR[1:2], (333, 12.6), *FOUR[2:], (380, 3.2), (392, 0.6), (405, 0)]


def between(points, x):
    """A smooth curve through points that does not swing over them (Fritsch and Carlson)."""
    if not points[0][0] <= x <= points[-1][0]:
        return 0.0
    d = [(q[1] - p[1]) / (q[0] - p[0]) for p, q in zip(points, points[1:], strict=False)]
    m = [d[0]] + [0.0 if a * b <= 0 else 2 * a * b / (a + b) for a, b in zip(d, d[1:], strict=False)] + [d[-1]]
    i = min(sum(x >= p[0] for p in points) - 1, len(d) - 1)
    (x0, y0), (x1, y1) = points[i], points[i + 1]
    h, t = x1 - x0, (x - x0) / (x1 - x0)
    return y0 * (1 + 2 * t) * (1 - t) ** 2 + m[i] * h * t * (1 - t) ** 2 + y1 * t * t * (3 - 2 * t) + m[i + 1] * h * t * t * (t - 1)


def light_in(nm):
    """How well a wavelength goes into quinine, with 1 at 347.5 nm."""
    return between(_IN, nm) / 14.20


def light_out(nm):
    return between(OUT, nm)


def absorbance(mg, cm=1.0):
    """The absorbance of quinine at 347.5 nm, from mg in a litre."""
    return PER_MG * mg * cm


def whole(a):
    """The share of the light that a cell with the absorbance a takes: its glow, when all of it is seen."""
    return 1 - 10 ** -a


def middle(a, p=0.4, q=0.6):
    """The share that is taken between two places of the way, p and q."""
    return 10 ** (-a * p) - 10 ** (-a * q)


TOP = log10(1.5) / 0.2                                         # the absorbance at which the middle fifth glows most
assert (round(absorbance(65), 2), round(whole(absorbance(65)), 2), round(absorbance(2.6), 3)) == (1.08, 0.92, 0.043)
assert (round(TOP, 2), round(TOP / PER_MG)) == (0.88, 53) and round(middle(absorbance(130)) / middle(absorbance(65)), 2) == 0.59


def bell(x, mid, sigma):
    return exp(-0.5 * ((x - mid) / sigma) ** 2)


def raman(nm):
    """Where water sends the light of a lamp by its OH bonds."""
    return 1e7 / (1e7 / nm - 3400)


assert (round(raman(350)), round(raman(340)), round(raman(387))) == (397, 384, 446)


# ---------------------------------------------------------------------------------------------- drawing
def words(c, x, y, *rows, pos="center", color="ink", line=0.42, **kw):
    """Rows of words, the first one at (x, y)."""
    for k, t in enumerate(rows):
        c.text((x, y - k * line), t if t.startswith("$") else STRUT + t, pos=pos, color=color, gap=0, **kw)


def rect(c, x0, y0, x1, y1, color="ink", fill=None, k=0.85, width=0.9, layer=None):
    kw = {} if layer is None else {"layer": layer}
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=tint(fill, k) if fill else None, **kw)


def graph(c, where, xr, yr, xt, yt, xname, yname, low=0.85, high=0.5, over=0.2, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle."""
    f = pl.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.3, where[3] + high, yname, pos="right")
    return f


def ball(c, x, y, r=0.09, color=ANALYTE, open_=False, width=1.0):
    c.circle((x, y), r, n=28, color=color, width=width, fill="white" if open_ else color, layer=MARK)


def photon(c, p, q, color=IN, wave=0.34, high=0.09, width=1.1, head=0.3):
    """A photon from p to q: a wavy line with a head. A longer wave is a smaller photon."""
    d = hypot(q[0] - p[0], q[1] - p[1])
    a, long = atan2(q[1] - p[1], q[0] - p[0]), d - head
    n = max(1, round(long / wave))
    pts = []
    for i in range(10 * n + 1):
        s = long * i / (10 * n)
        t = high * sin(2 * pi * i / 10)
        pts.append((p[0] + s * cos(a) - t * sin(a), p[1] + s * sin(a) + t * cos(a)))
    c.path(pts, color=color, width=width)
    c.arrow((p[0] + long * cos(a), p[1] + long * sin(a)), q, color=color, width=width)


def cell(c, x, y, s, a, h=None, n=40, strong=0.95, color=GLOW):
    """A cell of the width s with its lower left corner at (x, y), and its glow: the blue is as strong as the light that is
    taken there. The light comes from the left; a is the absorbance of the whole way."""
    h = s if h is None else h
    first = whole(a / n) if a else 1
    for i in range(n):
        k = strong * 10 ** (-a * i / n) * (1 if a > 0.7 else (first / whole(0.7 / n)) ** 0.5) if a else 0
        x0, x1 = x + s * i / n, x + s * (i + 1) / n + (0.01 if i < n - 1 else 0)
        c.path([(x0, y), (x1, y), (x1, y + h), (x0, y + h)], closed=True, color=None, fill=tint(color, 1 - 0.85 * k), layer=BACK)
    rect(c, x, y, x + s, y + h, color=GLASS, width=1.6)


def lamp(c, x, y, r=0.42, color=LAMP):
    """A lamp: a disc with short rays."""
    for i in range(8):
        a = i * pi / 4 + pi / 8
        c.segment((x + 1.2 * r * cos(a), y + 1.2 * r * sin(a)), (x + 1.6 * r * cos(a), y + 1.6 * r * sin(a)), color=color, width=1.0)
    c.circle((x, y), r, n=40, color=color, width=1.2, fill=tint(color, 0.75))


BEHIND = "#C2C6CC"                                             # clear water in front of something dark


def blend(color, base, k):
    """The colour that lies the share k of the way from base to color."""
    a, b = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (color, base))
    return "#" + "".join(f"{round(v + (u - v) * k):02X}" for u, v in zip(a, b, strict=True))


def bottle(c, x, y, s=1.0, a=None, color=GLOW):
    """A closed bottle that stands on (x, y), 1.5 wide and 4.2 high for s = 1. a is an absorbance: the light from the left then
    makes a glow at the left edge."""
    w, half = 0.75, []
    for u, v in ((0.75, 0), (0.75, 2.5), (0.66, 2.85), (0.4, 3.25), (0.27, 3.55), (0.27, 3.9)):
        half.append((u, v))
    if a:
        n = 36
        for i in range(n):
            u0, u1 = -w + 2 * w * i / n, -w + 2 * w * (i + 1) / n + (0.02 if i < n - 1 else 0)
            k = 0.9 * 10 ** (-a * i / n)
            c.path([(x + s * u0, y + 0.03 * s), (x + s * u1, y + 0.03 * s), (x + s * u1, y + 2.5 * s), (x + s * u0, y + 2.5 * s)], closed=True, color=None,
                   fill=blend(color, BEHIND, k), layer=BACK)
    c.path([(x + s * u, y + s * v) for u, v in half] + [(x - s * u, y + s * v) for u, v in reversed(half)], closed=True, color=GLASS, width=1.5)
    c.segment((x - 0.75 * s, y + 2.5 * s), (x + 0.75 * s, y + 2.5 * s), color=GLASS, width=0.7)
    rect(c, x - 0.33 * s, y + 3.9 * s, x + 0.33 * s, y + 4.2 * s, color=GLASS, fill=GLASS, k=0.4)


def molecule(c, x, y, r=0.3, bright=False, turn=0.0):
    """A glowing molecule as two flat rings that share a side."""
    for k in (-1, 1):
        u, v = x + k * 0.866 * r * cos(turn), y + k * 0.866 * r * sin(turn)
        c.path([(u + r * cos(turn + pi / 6 + i * pi / 3), v + r * sin(turn + pi / 6 + i * pi / 3)) for i in range(6)], closed=True, color=GLOW, width=1.2,
               fill=tint(GLOW, 0.45 if bright else 0.85), layer=FILL)


def rungs(c, x0, x1, y, n=4, step=0.16, color="ink", width=1.6):
    """A level with its fine rungs above it."""
    c.segment((x0, y), (x1, y), color=color, width=width)
    for i in range(1, n + 1):
        c.segment((x0, y + i * step), (x1, y + i * step), color=GREY, width=0.6)


def hills(c, f, g, levels, color, box, n=90, fill=0.86):
    """Lines of equal height of g(in, out) on the frame f, which has the light out on the flat axis and the light in on the other one.
    box is (out0, out1, in0, in1)."""
    x0, x1, y0, y1 = box
    m = [[g(y0 + (y1 - y0) * j / n, x0 + (x1 - x0) * i / n) for i in range(n + 1)] for j in range(n + 1)]
    for k, level in enumerate(levels):
        for line in rings(m, level):
            pts = [f(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / n) for i, j in line]
            c.path(pts, closed=True, color=color, width=0.8, fill=tint(color, fill - 0.62 * fill * k / max(1, len(levels) - 1)), layer=BACK)


def rings(m, level):
    """Closed lines of the height `level` in a table m[j][i], by marching squares. The edge of the table must be lower."""
    ends = {}
    n, w = len(m) - 1, len(m[0]) - 1

    def cut(i, j, k, o):
        a, b = m[j][i], m[o][k]
        t = (level - a) / (b - a)
        return (("h", i, j) if j == o else ("v", i, j)), (i + t * (k - i), j + t * (o - j))

    place = {}
    for j in range(n):
        for i in range(w):
            corner = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            hit = []
            for (a, b), (u, v) in zip(corner, corner[1:] + corner[:1], strict=True):
                if (m[b][a] > level) != (m[v][u] > level):
                    (a, b), (u, v) = sorted([(a, b), (u, v)])
                    key, p = cut(a, b, u, v)
                    place[key] = p
                    hit.append(key)
            for p, q in zip(hit[::2], hit[1::2], strict=True):
                ends.setdefault(p, []).append(q)
                ends.setdefault(q, []).append(p)
    out = []
    while ends:
        first = next(iter(ends))
        line, now, last = [first], ends[first][0], first
        while now != first:
            line.append(now)
            nxt = [q for q in ends[now] if q != last] or [first]
            last, now = now, nxt[0]
        for k in line:
            ends.pop(k, None)
        out.append([place[k] for k in line])
    return out


def quinine_map(nm_in, nm_out):
    """The model Q of the map: two hills at the same light out, each on a scale of its own, so that both are 1 high, with a valley
    between them that is deeper than the measured one."""
    t = min(1, max(0, (nm_in - 285) / 35))
    return max(bell(nm_in, 250, 13), light_in(nm_in) * t * t * (3 - 2 * t)) * light_out(nm_out)


def partner_map(nm_in, nm_out):
    """The model R of the map."""
    return bell(nm_in, 335, 18) * bell(nm_out, 410, 22)


assert (round(partner_map(350, 450), 2), partner_map(365, 470) < 0.01) == (0.14, True)

__all__ = ["ANALYTE", "BACK", "BEHIND", "DISTURB", "EPS", "FILL", "FOUR", "FULL", "GLASS", "GLOW", "GREY", "HEAT", "IN", "LAMP", "LIFE", "MARK", "NARROW", "OUT", "PER_MG",
           "RIGHT", "SMALL", "TOP", "WRONG", "YIELD", "absorbance", "ball", "bell", "blend", "bottle", "cell", "cos", "cross", "exp", "graph", "hills", "hook", "hypot",
           "lamp", "light_in", "light_out", "log", "log10", "middle", "molecule", "page", "partner_map", "photon", "pi", "quinine_map", "raman",
           "rect", "rungs", "sin", "sqrt", "tint", "whole", "words"]
