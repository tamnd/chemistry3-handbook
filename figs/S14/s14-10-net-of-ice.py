"""S14, Chapter 10, fig:ice-net-of-ice. A piece of the net of ice from the measured places of the oxygen atoms, from two sides."""

import math

import numpy as np
from _s14 import MARK, page
from _s14_10 import A, net, pairs

from chb.figlib import FULL, figure, models
from chb.figlib import chem as ch


def paint(c, o, links, see, at, scale, r=0.17):
    """Balls and dotted lines from back to front. see(p) gives the place on the page in angstroms and the depth."""
    depth = [see(p)[2] for p in o]
    lo, hi = min(depth), max(depth)
    put = lambda p: (at[0] + scale * see(p)[0], at[1] + scale * see(p)[1])  # noqa: E731
    parts = []
    for i, j in links:
        for t in np.linspace(0.22, 0.78, 5):
            q = o[i] + t * (o[j] - o[i])
            parts.append((see(q)[2], lambda q=q: c.circle(put(q), 0.035, n=10, color=MARK, fill=MARK, width=0.2)))
    for p in o:
        z = (see(p)[2] - lo) / max(hi - lo, 1e-6)
        parts.append((see(p)[2], lambda p=p, z=z: ch.atom(c, put(p), "O", r=r * (0.8 + 0.3 * z), show="none")))
    for _, f in sorted(parts, key=lambda q: q[0]):
        f()
    return put


def turned(turn, tilt):
    """The view from the side: the channels (z of the crystal) stand upright, then the piece is turned and tilted."""
    return lambda p: models.view(np.array([p[0], p[2], -p[1]]), turn, tilt)


@figure("s14-10-net-of-ice", size=(FULL, 3.4), kind="crystal",
        alt="Two views of a piece of the net of ice. On the left from the side: layers of red balls, joined by dotted lines, and an arrow from above. On the right along the arrow: "
            "rings of six balls like the cells of a honeycomb, with nothing in the middle of a ring.")
def two(c):
    page(c, FULL, 3.4)
    c.text((0.3, 8.25), "(a)", pos="right", gap=0)
    c.text((6.9, 8.25), "(b)", pos="right", gap=0)
    o, _ = net(5, 5, 2)
    mid = 2 * np.array([A, 0, 0]) + 2 * np.array([-A / 2, A * math.sqrt(3) / 2, 0])      # the middle of a channel
    far = np.hypot(*(o - mid)[:, :2].T)
    o = o[far < 7.0]                               # a ring and the six rings around it
    assert len(o) == 24 * 4
    o = o - o.mean(axis=0)
    links = pairs(o)

    side = paint(c, o, links, turned(12, 14), (3.35, 3.9), 0.4)
    top = max(side(p)[1] for p in o)
    c.arrow((3.35, top + 1.15), (3.35, top + 0.3), color=MARK, width=2.0)
    c.text((3.6, top + 0.8), "look along here", pos="right", gap=0, size="small", color=MARK)
    front = o[np.argsort(-o[:, 2])[:24]]            # the other layers lie behind these
    paint(c, front, pairs(front), lambda p: (p[0], p[1], p[2]), (10.0, 4.3), 0.42)
    c.text((3.35, 0.4), "from the side", size="small")
    c.text((10.0, 0.4), "along the channels", size="small")
