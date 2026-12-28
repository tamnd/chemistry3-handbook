"""Shared by the figures of Chapter 11 of P9: the end of a chain seen from the front, lobes with their signs, chains and rings with marked ends.

Blue is plus and orange is minus, and a sign is no charge. An angle is a turn like the hands of a clock, in degrees. The mark of the outer group
is black and that of the inner group is white. The numbers of the orbitals are those of a chain in which each atom counts the same,
c(j, r) = sqrt(2/(N+1)) sin(j r pi/(N+1)).
"""

from _p9_mea import BACK, BAD, DONE, FILL, FULL, GLOW, GREY, HEAT, INK, PALE, STAR, card, figure, grid, lines, math, np, page, photon, star, tint, wavy, way, words

PLUS, MINUS, NONE = "#1D4ED8", "#B45309", "#9CA3AF"
RED, BLUE = "#C62828", "#1E5AA8"          # the two sides of a strip of paper
SAME, AGAINST = "the same way", "against each other"


def coefficient(atoms, j, r):
    """The number of atom r (from 1) in the orbital j (from 1) of a chain."""
    return math.sqrt(2 / (atoms + 1)) * math.sin(j * r * math.pi / (atoms + 1))


def sign(v):
    return PLUS if v > 0 else MINUS


def turned(x, y, u, v, angle):
    """The point (u, v), seen from (x, y), after a turn like the hands of a clock."""
    a = math.radians(angle)
    return x + u * math.cos(a) + v * math.sin(a), y - u * math.sin(a) + v * math.cos(a)


def lobe(c, x, y, long, angle, color, fat=0.36, soft=0.45):
    """One lobe with its point at (x, y). It points up at angle 0."""
    pts = []
    for t in np.linspace(0, 2 * math.pi, 48, endpoint=False):
        up = long * (1 - math.cos(t)) / 2
        side = fat * long * math.sin(t) * math.sqrt(max(0.0, (1 - math.cos(t)) / 2)) * 1.25
        pts.append(turned(x, y, side, up, angle))
    c.polygon(pts, fill=tint(color, soft), color=color, width=0.9, layer=FILL)


def orbital(c, x, y, value, scale=1.0, angle=0):
    """A p orbital of the size and the sign of `value`: the upper lobe has its sign and the lower lobe the opposite one."""
    long = scale * abs(value)
    lobe(c, x, y, long, angle, sign(value))
    lobe(c, x, y, long, angle + 180, sign(-value))
    c.circle((x, y), 0.055, color=INK, fill=INK, width=0.5)


def end(c, x, y, left=True, angle=0, up=None, size=0.62, arm=0.62):
    """An end of the chain from the front. `up` is the sign of the lobe that is above at angle 0, or None for lobes without a sign."""
    side = -1 if left else 1
    for s, fill in ((side, INK), (-side, "white")):
        q = turned(x, y, s * arm, 0, angle)
        c.segment((x, y), q, color=INK, width=1.3)
        c.circle(q, 0.13, color=INK, fill=fill, width=1.0)
    for k in (0, 180):
        color = NONE if up is None else sign(up if k == 0 else -up)
        lobe(c, x, y, size, angle + k, color)
    c.circle((x, y), 0.07, color=INK, fill=INK, width=0.5)


def pair(c, x, y, angles=(0, 0), ups=(None, None), wide=2.3, **kw):
    """Both ends from the front, with the middle at (x, y)."""
    end(c, x - wide / 2, y, True, angles[0], ups[0], **kw)
    end(c, x + wide / 2, y, False, angles[1], ups[1], **kw)


def curl(c, x, y, clock=True, r=0.95, color=DONE, width=1.5, a=140, b=40):
    """An arrow round (x, y) over the top, like the hands of a clock or against them."""
    if not clock:
        a, b = b, a
    t = np.radians(np.linspace(a, b, 30))
    pts = [(x + r * math.cos(u), y + r * math.sin(u)) for u in t]
    c.path(pts[:-6], color=color, width=width)
    c.arrow(pts[-7], pts[-1], color=color, width=width)


def bond(c, p, q, double=0, width=1.5, off=0.13):
    """A bond, with its second line on the left (+1) or on the right (-1) of the way from p to q."""
    c.segment(p, q, color=INK, width=width)
    if double:
        (x0, y0), (x1, y1) = p, q
        long = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / long * off * double, (x1 - x0) / long * off * double
        s = 0.12
        c.segment((x0 + nx + s * (x1 - x0), y0 + ny + s * (y1 - y0)), (x1 + nx - s * (x1 - x0), y1 + ny - s * (y1 - y0)), color=INK, width=width)


def wedge(c, p, q, front=True, wide=0.11, disc=True):
    """A bond from p to q that comes towards the reader (full) or goes away (dashed), with a black disc for a methyl group."""
    (x0, y0), (x1, y1) = p, q
    long = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long, (y1 - y0) / long
    if front:
        c.polygon([p, (x1 - uy * wide, y1 + ux * wide), (x1 + uy * wide, y1 - ux * wide)], fill=INK, color=INK, width=0.5, layer=FILL)
    else:
        for k in range(1, 7):
            s = k / 7
            h = wide * s
            c.segment((x0 + s * (x1 - x0) - uy * h, y0 + s * (y1 - y0) + ux * h), (x0 + s * (x1 - x0) + uy * h, y0 + s * (y1 - y0) - ux * h), color=INK, width=1.1)
    if disc:
        c.circle((x1 + 0.1 * ux, y1 + 0.1 * uy), 0.15, color=INK, fill=INK, width=0.5)


def polar(x, y, r, a):
    return x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))


def chain4(c, x, y, outer=(True, True), s=0.8):
    """Hexa-2,4-diene, ready to close to the right. (x, y) is the middle, and `outer` says whether the upper and the lower mark point outwards."""
    x -= 0.45 * s
    p2, p3 = (x, y + s / 2), (x, y - s / 2)
    p1, p4 = polar(*p2, s, 30), polar(*p3, s, -30)
    bond(c, p2, p3)
    bond(c, p2, p1, double=-1)
    bond(c, p3, p4, double=1)
    for p, out, k in ((p1, outer[0], 1), (p4, outer[1], -1)):
        q = polar(*p, 0.62 * s, 90 * k if out else -30 * k)
        bond(c, p, q)
        c.circle(q, 0.15, color=INK, fill=INK, width=0.5)


def ring4(c, x, y, front=(True, True), s=0.95):
    """3,4-Dimethylcyclobutene. `front` says for the upper and the lower mark whether it comes towards the reader."""
    x -= 0.3 * s
    h = s / 2
    a, b, d, e = (x - h, y + h), (x - h, y - h), (x + h, y - h), (x + h, y + h)
    bond(c, b, a, double=-1)
    bond(c, a, e)
    bond(c, b, d)
    bond(c, d, e)
    wedge(c, e, polar(*e, 0.62 * s, 40), front[0])
    wedge(c, d, polar(*d, 0.62 * s, -40), front[1])


def hexagon(x, y, s):
    return [polar(x, y, s, a) for a in (30, 90, 150, 210, 270, 330)]


def chain6(c, x, y, s=0.75):
    """(2E,4Z,6E)-Octa-2,4,6-triene, ready to close to the right."""
    x -= 0.3 * s
    p = hexagon(x, y, s)
    for k in range(5):
        bond(c, p[k], p[k + 1], double=1 if k % 2 == 0 else 0)
    for q, a in ((p[0], 30), (p[5], -30)):
        r = polar(*q, 0.65 * s, a)
        bond(c, q, r)
        c.circle(r, 0.15, color=INK, fill=INK, width=0.5)


def ring6(c, x, y, front=(True, True), s=0.75):
    """5,6-Dimethylcyclohexa-1,3-diene."""
    x -= 0.3 * s
    p = hexagon(x, y, s)
    for k in range(6):
        bond(c, p[k], p[(k + 1) % 6], double=1 if k in (1, 3) else 0)
    wedge(c, p[0], polar(*p[0], 0.7 * s, 30), front[0])
    wedge(c, p[5], polar(*p[5], 0.7 * s, -30), front[1])


def level(c, x, y, wide=0.9, electrons=0, color=INK):
    """A level with its electrons as small arrows."""
    c.segment((x - wide / 2, y), (x + wide / 2, y), color=color, width=1.8)
    for k in range(electrons):
        u = x + (0 if electrons == 1 else (k - 0.5) * 0.3)
        d = 0.21 if k == 0 else -0.21
        c.arrow((u, y - d), (u, y + 1.15 * d), color=color, width=1.1)


__all__ = [
    "AGAINST",
    "BACK",
    "BAD",
    "BLUE",
    "DONE",
    "FILL",
    "FULL",
    "GLOW",
    "GREY",
    "HEAT",
    "INK",
    "MINUS",
    "NONE",
    "PALE",
    "PLUS",
    "RED",
    "SAME",
    "STAR",
    "bond",
    "card",
    "chain4",
    "chain6",
    "coefficient",
    "curl",
    "end",
    "figure",
    "grid",
    "level",
    "lines",
    "lobe",
    "math",
    "np",
    "orbital",
    "page",
    "pair",
    "photon",
    "polar",
    "ring4",
    "ring6",
    "sign",
    "star",
    "tint",
    "turned",
    "wavy",
    "way",
    "words",
]
