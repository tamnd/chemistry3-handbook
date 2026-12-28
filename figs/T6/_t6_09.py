"""Shared by the figures of T6, Chapter 9 "Inside a Pellet": the numbers of the bead, the profiles, the curves, and the drawings of beads and pores.

Our bead is invented: 4 mm wide, 1 g for each cubic centimetre, half of it pores of 10 nm, first order with k = 1 for each second, and a
coefficient of 1.0e-9 m2/s for the way inside. The modulus is L times the root of k over D, and L is the volume divided by the outer surface
(docs/plan/volumes/T6.md, Table D). An `assert` compares each printed number.
"""

import math

from _t6 import A, B, FILL, GREY, LINE, MAIN, MARK, REAL, plot, root, tint, words

K, D = 1.0, 1.0e-9                                                  # 1/s and m2/s
REACH = math.sqrt(D / K) * 1e6                                      # how far a molecule gets, in micrometres
CLAY = "#A8876A"                                                    # the solid of the bead
METAL = "#374151"


def same(a, b, digits):
    assert round(a, digits) == round(b, digits), (a, b)


# ------------------------------------------------------------------------------------------ the three shapes
def slab(p):
    """The effectiveness factor of a slab."""
    return math.tanh(p) / p


def ball(p):
    """The effectiveness factor of a sphere. p has a third of the radius in it."""
    return (1 / math.tanh(3 * p) - 1 / (3 * p)) / p


def bessel(n, x):
    t = (x / 2) ** n
    s = t
    for k in range(1, 200):
        t *= (x / 2) ** 2 / (k * (k + n))
        s += t
    return s


def rod(p):
    """The effectiveness factor of a long cylinder. p has half of the radius in it."""
    return bessel(1, 2 * p) / (p * bessel(0, 2 * p))


def level(p, s):
    """The concentration in a slab, s = 0 in the middle and 1 at the open side, as a share of that outside."""
    return math.cosh(p * s) / math.cosh(p)


def modulus(mm, k=K, d=D):
    """The modulus of a sphere of this width in millimetres."""
    return mm * 1e-3 / 6 * math.sqrt(k / d)


def work(mm):
    """The share of our bead that works, for a bead of this width in millimetres."""
    return ball(modulus(mm))


for _p, _e, _m in ((0.1, 0.997, 0.995), (0.3, 0.971, 0.957), (0.5, 0.924, 0.887), (1, 0.762, 0.648), (2, 0.482, 0.266), (3, 0.332, 0.099), (5, 0.200, 0.013), (10, 0.100, 0.000)):
    same(slab(_p), _e, 3)
    same(level(_p, 0), _m, 3)
for _p, _e in ((1, 0.672), (2, 0.417), (3, 0.296), (10, 0.097), (1.215, 0.598)):
    same(ball(_p), _e, 3)
for _d, _e in ((4, 0.047), (2, 0.092), (1, 0.178), (0.2, 0.652)):
    same(work(_d), _e, 3)
same(modulus(4), 21, 0)
same(REACH, 32, 0)
same(work(1) / work(4), 3.8, 1)
same(work(2) / work(4), 1.97, 2)
same(work(0.05) / work(0.1), 1.11, 2)
WALL = 200.0                                                        # m2 for each gram, invented
GRAM = 4 / 3 * math.pi * 0.2 ** 3                                   # the mass of one bead of 4 mm in grams, with 1 g/cm3
same(1 / GRAM, 30, 0)
same(GRAM * WALL, 6.7, 1)
same(105 * 68 / WALL, 36, 0)
same(4 * math.pi * 0.04 / GRAM, 15, 1)


# ------------------------------------------------------------------------------------------ the way inside
def narrow(nm, free=1.0e-5, speed=474.7):
    """The coefficient of a gas in a pore of this width in nanometres: hits with neighbours and with the wall together."""
    return 1 / (1 / free + 3 / (nm * 1e-9 * speed))


same(narrow(10) * 1e6, 1.4, 1)
same(narrow(10) * 1e7 / 4, 3.4, 1)
same(narrow(10) / narrow(2), 4.5, 1)


# ------------------------------------------------------------------------------------------ axes
def powers(lo, hi):
    return list(range(lo, hi + 1))


def ten(k):
    """A power of ten as a tick of a logarithmic axis."""
    return {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100"}.get(k, f"$10^{{{k}}}$")


def loglog(c, box, xs, ys, xlabel, ylabel, lines=True, drop=0.8):
    """Axes with powers of ten. The function that it gives takes the numbers and not their logarithms."""
    at = plot(c, box, xs, ys, powers(math.ceil(xs[0]), math.floor(xs[1])), powers(math.ceil(ys[0]), math.floor(ys[1])), xlabel, ylabel, grid=lines, tick=ten, ytick=ten, drop=drop)
    return lambda u, v: at(math.log10(u), math.log10(v))


def trace(c, at, f, u0, u1, colour=REAL, width=2.0, dash="solid", n=120, layer=MAIN):
    """A curve on an axis with powers of ten."""
    pts = [u0 * (u1 / u0) ** (i / n) for i in range(n + 1)]
    c.path([at(u, f(u)) for u in pts], color=colour, width=width, dash=dash, layer=layer)


def depth(c, box, xlabel="place in the slab", ylabel="A, as a share of outside", ends=("middle", "open side")):
    """The axes of a profile in half a slab, from the middle to the open side."""
    at = plot(c, box, (0, 1), (0, 1), (), (0, 0.5, 1), "", ylabel, grid=True)
    words(c, box[0], box[1] - 0.35, ends[0], pos="right", gap=0)
    words(c, box[2], box[1] - 0.35, ends[1], pos="left", gap=0)
    if xlabel:
        words(c, (box[0] + box[2]) / 2, box[1] - 0.8, xlabel, colour="mutedtext")
    return at


# ------------------------------------------------------------------------------------------ beads and pores
def bead(c, x, y, r, colour=CLAY, spots=26, layer=MAIN):
    """A bead from outside: a disc with small dark spots."""
    c.circle((x, y), r, fill=tint(colour, 0.55), color=colour, width=1.2, layer=layer)
    for i in range(spots):
        a, q = 2.399963 * i, 0.88 * r * math.sqrt((i + 0.5) / spots)
        c.circle((x + q * math.cos(a), y + q * math.sin(a)), 0.035 + 0.015 * (i % 3), fill=colour, color=None, width=0, layer=layer)


def heap(c, x, y, r, rows=(7, 6, 5, 3), colour=CLAY):
    """A heap of beads that stands on the height y, with its middle at x."""
    for k, n in enumerate(rows):
        for i in range(n):
            bead(c, x + (2 * i - n + 1) * r, y + r + 1.73 * r * k, r, colour, spots=5)


def pore(c, pts, width, colour=CLAY, layer=FILL):
    """A pore of this width in centimetres along the points: white, with the solid at both sides."""
    w = width * 72 / 2.54
    c.path(pts, color=colour, width=w + 2.0, layer=layer)
    c.path(pts, color="#ffffff", width=w, layer=layer)


def crystal(c, x, y, r=0.1, layer=MARK):
    """A tiny crystal of metal on the wall."""
    c.polygon([(x + r * math.cos(math.pi / 6 + math.pi / 3 * i), y + r * math.sin(math.pi / 6 + math.pi / 3 * i)) for i in range(6)], fill=METAL, color=METAL, width=0.4, layer=layer)


def shades(c, x0, y0, x1, y1, f, colour=A, n=60, layer=FILL):
    """A box in strips whose tint follows f, from 0 to 1 along the box."""
    for i in range(n):
        u, v = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1.02) / n
        c.path([(u, y0), (v, y0), (v, y1), (u, y1)], closed=True, color=None, width=0, fill=tint(colour, 0.97 - 0.62 * f((i + 0.5) / n)), layer=layer)


def spokes(c, x, y, r0, r1, n, **kw):
    for i in range(n):
        a = 2 * math.pi * i / n
        c.segment((x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a), y + r1 * math.sin(a)), **kw)


# ------------------------------------------------------------------------------------------ a net of pores in space
LONG, WIDE = 7, 3                                                   # knots along the way, and across
SEED = 86


def links():
    """The 138 pores of a block with 7 times 3 times 3 knots, in a fixed order."""
    size, out = (LONG, WIDE, WIDE), []
    for a in range(3):
        for i in range(LONG):
            for j in range(WIDE):
                for k in range(WIDE):
                    p = (i, j, k)
                    if p[a] < size[a] - 1:
                        out.append((p, tuple(v + (n == a) for n, v in enumerate(p))))
    return out


def shut_links(percent, seed=SEED):
    """The closed pores: those with the smallest numbers in a fixed row of random numbers."""
    s, keys = seed, []
    for i, link in enumerate(links()):
        s = s * 48271 % 2147483647
        keys.append((s, i, link))
    return {e[2] for e in sorted(keys)[:math.floor(138 * percent / 100 + 0.5)]}


def neighbours(percent, seed=SEED):
    shut, near = shut_links(percent, seed), {}
    for a, b in links():
        near.setdefault(a, [])
        near.setdefault(b, [])
        if (a, b) not in shut:
            near[a].append(b)
            near[b].append(a)
    return near


def net(percent, seed=SEED):
    """All knots, the closed pores, and the shortest road from the left face to the right one, as a list of knots."""
    near = neighbours(percent, seed)
    front = [p for p in sorted(near) if p[0] == 0]
    back, road = dict.fromkeys(front), []
    while front and not road:
        more = []
        for a in front:
            for b in near[a]:
                if b not in back:
                    back[b] = a
                    more.append(b)
                    if b[0] == LONG - 1 and not road:
                        road = [b]
        front = more
    while road and back[road[-1]] is not None:
        road.append(back[road[-1]])
    return sorted(near), shut_links(percent, seed), road[::-1]


def passes(percent, seed=SEED):
    """What goes through the net in one second, as a share of what goes through when all pores are open."""
    near = neighbours(percent, seed)
    seen = [p for p in near if p[0] == 0]                           # knots that have a way to the left face
    for p in seen:
        seen += [q for q in near[p] if q not in seen]
    row = {p: i for i, p in enumerate(seen)}
    m = []
    for p in seen:                                                  # what comes to a knot is what leaves it
        line = [0.0] * (len(seen) + 1)
        line[row[p]] = len(near[p]) + 2.0 * ((p[0] == 0) + (p[0] == LONG - 1))
        for q in near[p]:
            line[row[q]] -= 1
        line[-1] = 2.0 * (p[0] == 0)                                # half a pore to the outside, where the level is 1
        m.append(line)
    n = len(m)
    for i in range(n):
        for j in range(i + 1, n):
            f = m[j][i] / m[i][i]
            if f:
                m[j] = [u - f * v for u, v in zip(m[j], m[i])]
    c = [0.0] * n
    for i in reversed(range(n)):
        c[i] = (m[i][n] - sum(m[i][j] * c[j] for j in range(i + 1, n))) / m[i][i]
    return sum(2 * c[row[p]] for p in seen if p[0] == LONG - 1) * LONG / WIDE ** 2


same(passes(0), 1, 9)
same(passes(40), 0.30, 2)
assert len(net(40)[2]) == 10

UNUSED = (GREY, LINE, B, root)
