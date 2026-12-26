"""B2, Chapter 12: chlorophyll a. The ring is computed from lengths and angles, and the double bonds are dealt by a small search."""

import math

from _b2_12 import ELECTRON, LEAF, OXYGEN, WRONG, arrow, lines, page, tint, words

from chb.figlib import BACK, FULL, figure

H = 3.55
MID, SCALE = (9.2, 4.95), 0.55


def places():
    """The atoms of the ring in angstroms. Each fifth part has the N toward the middle."""
    at = {}
    for (name, first), a in zip((("A", 1), ("B", 6), ("C", 11), ("D", 16)), (135, 45, -45, -135), strict=True):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        v = (u[1], -u[0])                                              # with the clock
        at["N" + name] = (2.05 * u[0], 2.05 * u[1])
        for k, (r, s) in enumerate(((2.85, -1.1), (4.2, -0.68), (4.2, 0.68), (2.85, 1.1))):
            at[first + k] = (r * u[0] + s * v[0], r * u[1] + s * v[1])
    at.update({5: (0, 3.4), 10: (3.4, 0), 15: (0, -3.4), 20: (-3.4, 0)})
    return at


def bonds():
    out = [(k, k + 1) for k in range(1, 20)] + [(20, 1)]
    return out + [(n, a) for n, a, b in (("NA", 1, 4), ("NB", 6, 9), ("NC", 11, 14), ("ND", 16, 19)) for a in (a, b)]


def double(edges, left):
    """Pairs of neighbours so that each atom of left is in exactly one pair."""
    if not left:
        return []
    a = min(left, key=str)
    for e in edges:
        if a in e and set(e) <= left:
            rest = double(edges, left - set(e))
            if rest is not None:
                return [e, *rest]
    return None


DOUBLE = double(bonds(), {k for k in range(1, 21) if k not in (17, 18)} | {"NB", "ND"})
assert len(DOUBLE) == 10


@figure("b2-12-ring-with-magnesium", size=(FULL, H), aspect="auto", kind="structure",
        alt="The structure of chlorophyll a. A large flat ring of four five-membered rings with nitrogen holds a magnesium ion in its middle. A band of colour marks the chain of "
            "double and single bonds round the ring. A long tail with four CH3 branches hangs at the lower left. An arrow at a CH3 on the upper right says: CHO in chlorophyll b.")
def ring(c):
    page(c, FULL, H)
    at = {k: (MID[0] + SCALE * x, MID[1] + SCALE * y) for k, (x, y) in places().items()}

    def go(k, x, y):
        return at[k][0] + SCALE * x, at[k][1] + SCALE * y

    band = [at[k] for k in (*range(1, 17), "ND", 19, 20, 1)]
    c.path(band, color=tint(LEAF, 0.72), width=11, layer=BACK)

    def bond(p, q, two=False, side=0.0):
        d = math.dist(p, q)
        n = ((q[1] - p[1]) / d, -(q[0] - p[0]) / d)
        c.segment(p, q, color="ink", width=1.1)
        if two:
            c.segment((p[0] + 0.08 * side * n[0] + 0.12 * (q[0] - p[0]), p[1] + 0.08 * side * n[1] + 0.12 * (q[1] - p[1])),
                      (q[0] + 0.08 * side * n[0] - 0.12 * (q[0] - p[0]), q[1] + 0.08 * side * n[1] - 0.12 * (q[1] - p[1])), color="ink", width=1.1)

    def cut(p, q, r=0.17):
        """The place on the way from p to q that leaves room for a letter at p."""
        d = math.dist(p, q)
        return p[0] + r * (q[0] - p[0]) / d, p[1] + r * (q[1] - p[1]) / d

    five = {k: tuple(sum(at[j][i] for j in (n, *range(a, a + 4))) / 5 for i in (0, 1)) for n, a in (("NA", 1), ("NB", 6), ("NC", 11), ("ND", 16)) for k in (n, *range(a, a + 4))}
    for a, b in bonds():
        p, q = at[a], at[b]
        two = (a, b) in DOUBLE
        m = five[a if a in five else b] if (a in five and b in five and five[a] == five[b]) else MID
        side = 1 if ((q[1] - p[1]) * (m[0] - p[0]) - (q[0] - p[0]) * (m[1] - p[1])) > 0 else -1
        if isinstance(a, str):
            p = cut(p, q)
        bond(p, q, two, side)
    for n in ("NA", "NB", "NC", "ND"):
        words(c, *at[n], "N", ELECTRON)
        c.segment(cut(at[n], MID, 0.2), cut(MID, at[n], 0.38), color="mutedtext", width=1.0)
    c.circle(MID, 0.36, fill=tint(LEAF, 0.4), color=LEAF, width=1.2)
    c.text(MID, "Mg", gap=0)
    # what hangs on the ring
    for k, (x, y), t, pos in ((2, (-1.35, 0.55), "CH₃", "left"), (12, (1.35, -0.55), "CH₃", "right"), (18, (-1.35, 0.55), "CH₃", "left"), (7, (0.55, 1.35), "CH₃", "above")):
        bond(at[k], go(k, x, y))
        words(c, *go(k, x + (0.12 if x > 1 else -0.12 if x < -1 else 0), y + (0.42 if pos == "above" else 0)), t, WRONG if k == 7 else "ink", "center" if pos == "above" else pos)
    a, b = go(3, -0.55, 1.35), go(3, 0.35, 2.4)
    bond(at[3], a)
    bond(a, b, True, 1)
    a, b = go(8, 1.35, 0.55), go(8, 2.2, -0.5)
    bond(at[8], a)
    bond(a, b)
    # the fifth ring
    e1, e2 = (MID[0] + 1.75 * SCALE, MID[1] - 4.75 * SCALE), (MID[0] + 0.3 * SCALE, MID[1] - 4.75 * SCALE)
    bond(at[13], e1)
    bond(e1, e2)
    bond(e2, at[15])
    o = (e1[0] + 0.45, e1[1] - 0.6)
    bond(e1, cut(o, e1, 0.2), True, 1)
    words(c, *o, "O", OXYGEN)
    bond(e2, (e2[0] - 0.05, e2[1] - 0.45))
    words(c, e2[0] - 0.05, e2[1] - 0.68, "COOCH₃")
    # the tail
    x, y = at[17]
    chain = [(x - 0.35, y - 0.6), (x - 0.95, y - 0.75), (x - 1.35, y - 1.25), (x - 1.95, y - 1.1)]
    bond(at[17], chain[0])
    bond(chain[0], chain[1])
    bond(chain[1], chain[2])
    bond(chain[2], cut(chain[3], chain[2], 0.18))
    o = (chain[2][0] + 0.15, chain[2][1] - 0.6)
    bond(chain[2], cut(o, chain[2], 0.2), True, 1)
    words(c, *o, "O", OXYGEN)
    words(c, *chain[3], "O", OXYGEN)
    p = [(chain[3][0] - 0.55 * (k + 1), 1.75 + (0.16 if k % 2 else -0.16)) for k in range(8)]
    x, y = p[-1]
    p += [(x - 0.45 + (0.32 if k % 2 else 0.0), y + 0.35 + 0.5 * k) for k in range(8)]
    assert len(p) == 16
    bond(cut(chain[3], p[0], 0.18), p[0])
    for k, (a, b) in enumerate(zip(p, p[1:])):
        bond(a, b, k == 1, -1)
    for k in (2, 6):
        s = 1 if k % 2 else -1
        bond(p[k], (p[k][0], p[k][1] + 0.5 * s))
    bond(p[10], (p[10][0] - 0.5, p[10][1]))
    bond(p[14], (p[14][0] - 0.5, p[14][1]))
    lines(c, 3.2, 5.5, ["the tail:", "sits in fat"], "mutedtext")
    lines(c, 3.2, 7.9, ["the ring:", "takes up light"], LEAF)
    arrow(c, (4.6, 7.7), (6.6, 6.75), LEAF, 0.9)
    q = go(7, 0.55, 1.77)
    arrow(c, (q[0] + 1.05, q[1] + 0.55), (q[0] + 0.42, q[1] + 0.12), WRONG, 1.0)
    words(c, q[0] + 0.35, q[1] + 0.85, "CHO in chlorophyll b", WRONG)
