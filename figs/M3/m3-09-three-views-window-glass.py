"""M3, Chapter 9, fig:lum-three-views. Window glass for the eye, as atoms and on paper."""

import numpy as np
from _m3_09 import BACK, FILL, LINE, MARK, SUN, blob, cross, grains, page, rect, words

from chb.figlib import FULL, figure

H = 2.8
COLOURS = "real"


def net(x0, y0, x1, y1, step=0.86, seed=5):
    """A net without a pattern: the borders of irregular cells. Each corner is a silicon atom with three drawn neighbours."""
    links = {}
    for cell in grains(x0 - 0.6, y0 - 0.6, x1 + 0.6, y1 + 0.6, step, seed, 0.26):
        for p, q in zip(cell, cell[1:] + cell[:1], strict=True):
            a, b = sorted([(round(p[0], 2), round(p[1], 2)), (round(q[0], 2), round(q[1], 2))])
            if a != b:
                links[a, b] = 1
    names = sorted({p for k in links for p in k})
    at = np.array(names)
    pair = np.array([(names.index(a), names.index(b)) for a, b in links])
    for _ in range(500):                                    # springs of one length along the links, and a push between all corners
        push = np.zeros_like(at)
        d = at[pair[:, 1]] - at[pair[:, 0]]
        long = np.linalg.norm(d, axis=1, keepdims=True)
        f = 0.12 * (long - 0.56) * d / long
        np.add.at(push, pair[:, 0], f)
        np.add.at(push, pair[:, 1], -f)
        e = at[:, None] - at[None]
        r = np.linalg.norm(e, axis=2) + np.eye(len(at))
        push += (0.05 * np.maximum(0, 0.8 - r)[:, :, None] * e / r[:, :, None]).sum(axis=1)
        at = at + push
    ends = [(tuple(at[i]), tuple(at[j])) for i, j in pair]
    return [k for k in ends if all(x0 < p[0] < x1 and y0 < p[1] < y1 for p in k)]


@figure("m3-09-three-views-window-glass", size=(FULL, H), kind="three-views",
        alt="Three pictures of window glass. For the eye: a window through which one sees a tree. The atoms: a net of small silicon and larger oxygen atoms, whose rings have different sizes "
            "and no order. On paper: a filled band below and an empty band above; an arrow of visible light starts in the filled band and ends in the gap between them.")
def views(c):
    page(c, FULL, H)
    for x in (4.25, 9.15):
        c.segment((x, 0.35), (x, 6.7), color="muted", width=0.6)
    for x, t in ((2.1, "for the eye"), (6.7, "the atoms"), (11.3, "on paper")):
        words(c, x, 6.6, t)
    # the pane
    rect(c, 0.55, 1.75, 3.65, 5.9, colour="#8A6B45", width=3.0, fill="#D8ECF7", layer=BACK)
    c.polygon([(0.6, 1.8), (3.6, 1.8), (3.6, 2.8), (0.6, 2.55)], color=None, fill="#A9CF9A", layer=BACK)
    c.segment((2.3, 2.6), (2.3, 3.7), color="#7C5A36", width=4.0, layer=FILL)
    c.polygon(blob(2.3, 4.2, 0.72, 0.8, 4), color="#3F7D4E", width=0.8, fill="#7DB98A", layer=FILL)
    for a in (0, 0.28):
        c.segment((0.85 + a, 4.5), (1.35 + a, 5.4), color="#FFFFFF", width=2.0, layer=FILL)
    words(c, 2.1, 1.05, ["a pane that one", "looks through"])
    # the net
    links = net(4.75, 1.75, 8.75, 6.0)
    corners = {}
    for a, b in links:
        c.segment(a, b, color=LINE, width=0.9, layer=BACK)
        for p in (a, b):
            corners[p] = corners.get(p, 0) + 1
        c.circle(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), 0.13, color="#9F1239", width=0.6, fill="#F3A6A6", layer=FILL)
    for p in corners:
        c.circle(p, 0.085, color="#374151", width=0.6, fill="#D6B25E", layer=MARK)
    words(c, 6.95, 1.05, ["silicon and oxygen,", "a net without a pattern"])
    # the bands
    x0, x1 = 10.3, 12.0
    for y in range(12):
        c.segment((x0, 1.85 + 0.1 * y), (x1, 1.85 + 0.1 * y), color="ink", width=1.8)
        c.segment((x0, 4.85 + 0.1 * y), (x1, 4.85 + 0.1 * y), color="muted", width=0.7)
    c.path([(10.75, 2.95), (10.75, 3.95)], color=SUN, width=2.4, arrow="->", layer=MARK)
    cross(c, 10.75, 4.2, 0.14)
    words(c, 11.05, 3.4, "light", pos="right", gap=0)
    c.path([(12.4, 2.98), (12.4, 4.82)], color="ink", width=0.8, arrow="<->")
    words(c, 12.52, 3.9, "gap", pos="right", gap=0)
    words(c, 11.3, 1.05, ["a full band, an empty one,", "and a wide gap"])
