"""F7, Chapter 10, fig:cmb-square-of-four. The same four sign patterns on a square and on a tetrahedron."""

from _f7_10 import CLASS, CORNERS, EDGE, FILL, INK, PAPER, SIGNS, act, atom, beads, bond, disc, page, paint, spot3, square

from chb.figlib import FULL, figure

FLAT = [(1, 1, 1, 1), (1, 1, -1, -1), (1, -1, -1, 1), (1, -1, 1, -1)]
SPOTS = [(1, 1, 0), (-1, 1, 0), (-1, -1, 0), (1, -1, 0)]


def families(g, places, sets):
    """Which patterns are carried into each other, or into the opposite, by the moves of a box."""
    def look(m, v):
        out = [0] * len(v)
        for p, x in zip(places, v, strict=True):
            q = act(m, p)
            out[min(range(len(v)), key=lambda i: sum((a - b) ** 2 for a, b in zip(places[i], q, strict=True)))] = x
        return tuple(out)
    moves = [m for one in CLASS[g] for m in one]
    return sorted({frozenset(k for k, w in enumerate(sets) for m in moves if look(m, v) in (w, tuple(-x for x in w))) for v in sets}, key=min)


@figure("f7-10-square-of-four", size=(FULL, 2.75), kind="drawing",
        alt="Two boxes. Left, a square, seen from above: the pattern with four plus signs is by itself, the two patterns with plus and minus on opposite sides stand together, and the pattern with alternating signs is by itself. That is 1, 2, 1. Right, a tetrahedron: the pattern with four plus signs is by itself, and the three patterns with two plus and two minus stand together. That is 1, 3.")
def patterns(c):
    page(c, FULL, 2.75)
    assert [len(f) for f in families("D4h", SPOTS, FLAT)] == [1, 2, 1]
    assert [len(f) for f in families("Td", CORNERS, SIGNS)] == [1, 3]
    c.text((3.35, 6.55), "on a square")
    c.text((10.1, 6.55), "on a tetrahedron")
    c.segment((6.73, 0.3), (6.73, 6.7), color="light", width=0.9)
    word = {1: "+", -1: "-"}
    for x0, x1, y0, y1, n in ((0.2, 6.4, 0.25, 2.05, 1), (0.2, 6.4, 2.25, 4.05, 2), (0.2, 6.4, 4.25, 6.05, 1), (7.05, 13.3, 0.25, 2.05, 1), (7.05, 13.3, 2.25, 6.05, 3)):
        square(c, (x0, y0), (x1, y1), color="light", fill=PAPER, width=0.9)
        c.text((x0 + 0.45, (y0 + y1) / 2), str(n), size="large")
    for values, at, turn in ((FLAT[0], (3.6, 1.15), 45), (FLAT[1], (2.6, 3.15), 45), (FLAT[2], (4.7, 3.15), 45), (FLAT[3], (3.6, 5.15), 45)):
        beads(c, at, 0.75, values, big=0.36, start=turn, words=[word[x] for x in values])
    spots = ((10.5, 1.2), (9.3, 5.15), (11.7, 5.15), (10.5, 3.3))
    for values, at in zip(SIGNS, spots, strict=True):
        v = (28, 16, 0.42, at)
        parts = [q for p in CORNERS for q in bond(c, v, (0, 0, 0), p, width=1.4)] + atom(c, v, (0, 0, 0), r=0.05)
        for p, x in zip(CORNERS, values, strict=True):
            q, d = spot3(p, v)
            parts.append((d, lambda q=q, x=x: (c.path(disc(q, 0.21), closed=True, color=EDGE[x], fill=FILL[x], width=0.9), c.label(q, word[x], pos="center", size="footnotesize", color=INK[x]))))
        paint(parts)
