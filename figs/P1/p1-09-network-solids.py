"""P1, Chapter 9, fig:bon-network-solids. Two nets of shared pairs without an end, and wax with its long molecules."""

import numpy as np

from chb.figlib import FULL, crystal, figure
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

_c = crystal.diamond("C")
assert crystal.neighbours(_c)[0] == 4                  # each carbon atom of diamond has four neighbours
BOND = 3 ** 0.5 / 4                                    # a quarter of the diagonal of the cell


def near(p, q):
    return abs(np.linalg.norm(p - q) - BOND) < 1e-6


_all = [np.asarray(p) for _, p in crystal.sites(_c)]
NET = [p for p in _all if any(near(p, q) for q in _all)]       # without the four corners that have no neighbour here
_far = [np.asarray(p) + (i, j, k) for _, p in _c.basis for i in range(-1, 3) for j in range(-1, 3) for k in range(-1, 3)]


def net(c, atom, middle=None, r=0.075):
    """The net of diamond with the atom at each knot, and with another atom in the middle of each line. A line to an
    atom outside the drawing is a short piece."""
    parts = [(float(c.camera.depth(p)), 1, (p, atom, r)) for p in NET]
    for p in NET:
        next_to = [q for q in _far if near(p, q)]
        assert len(next_to) == 4
        for q in next_to:
            inside = any(np.allclose(q, s) for s in NET)
            u, half = (q - p) / BOND, BOND * (0.5 if inside else 0.36)
            for a, b in ((0.9 * r, half / 2), (half / 2, half)):
                parts.append((float(c.camera.depth(p + u * (a + b) / 2)), 0, (p + u * a, p + u * b)))
            if middle and inside:
                parts.append((float(c.camera.depth((p + q) / 2)), 1, ((p + q) / 2, middle, 0.75 * r)))
    for _, kind, what in sorted(parts, key=lambda t: t[:2]):
        if kind == 0:
            c.segment(c.P(what[0]), c.P(what[1]), color="muted", width=1.6)
        else:
            el.atom(c, c.P(what[0]), what[1], r=what[2], show="none")


def chain(c, x, y, n, r=0.42):
    """A piece of a long molecule: n carbon atoms in a zigzag, with two hydrogen atoms on each."""
    spots = [(x + 1.0 * k, y + (0.45 if k % 2 else 0.0)) for k in range(n)]
    for k, (u, v) in enumerate(spots):
        s = 1 if k % 2 else -1
        for dx in (-0.28, 0.28):
            el.atom(c, (u + dx, v + 0.62 * s), "H", r=0.24, show="none")
    for a, b in zip(spots, spots[1:], strict=False):
        c.segment(a, b, color="muted", width=2.2)
    for p in spots:
        el.atom(c, p, "C", r=r * 0.8, show="none")


@figure("p1-09-network-solids", size=(FULL, 2.3), panels=3, share=False, view=(24, 14), kind="structure",
        alt="Three pictures. Diamond: carbon atoms in a net in space, each joined to four others, and the lines go on over "
            "the edge. Silica: the same net with silicon atoms at the knots and one oxygen atom in the middle of each "
            "line. Candle wax: four long zigzag molecules of carbon and hydrogen side by side, with empty gaps between "
            "them.")
def network_solids(a, b, c):
    a.caption, b.caption, c.caption = "diamond", "silica, the simplest form", "candle wax"
    net(a, "C")
    net(b, "Si", "O")
    c.view(-0.9, 7.9, -1.0, 8.6)
    for k in range(4):
        chain(c, 0.0, 0.2 + 2.35 * k, 8)
