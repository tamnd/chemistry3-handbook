"""S14, Chapter 10, fig:ice-melt-the-net. A flat net of molecules melts from the right, in three pictures."""

import math

import numpy as np
from _s14 import MARK, page
from _s14_10 import ICE, WET, dots

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

R, D = 0.15, 0.54                                  # the ball, and the distance of two neighbours in the net
WIDE, COLS, ROWS = 3.55, 4, 8                      # the picture, and the places of the net
STEP_X, STEP_Y = D * 1.5, D * math.sqrt(3)


def honey():
    """The places of a net of sixes, column by column."""
    out = []
    for i in range(COLS):
        for j in range(ROWS // 2 + 1):
            x, y = i * STEP_X, j * STEP_Y + (STEP_Y / 2 if i % 2 else 0)
            out += [(x, y), (x + D, y)]
    return sorted(out)


NET = honey()
N = len(NET)
HIGH = max(y for _, y in NET)
AREA = 0.84                                        # the room of a molecule in the melt, compared with the net: drawn larger than it is


@figure("s14-10-melt-the-net", size=(FULL, 2.9), kind="particles",
        alt="Three pictures with the same number of molecules. (a) An open net of rings of six, joined by dotted lines. (b) The left half is still a net; on the right the "
            "molecules lie close together without order, and this part is lower. (c) All molecules lie close together without order, and the pile is the lowest.")
def melt(c):
    page(c, FULL, 2.9)
    n_all = []
    for k, (name, words, share) in enumerate((("(a)", "all ice", 0.0), ("(b)", "half melted", 0.5), ("(c)", "all water", 1.0))):
        x0, y0 = 0.45 + 4.4 * k, 1.15
        c.text((x0, 6.95), name, pos="right", gap=0)
        cut = round(N * (1 - share))
        solid = [(x0 + 0.25 + x, y0 + 0.3 + y) for x, y in NET[:cut]]
        for i, p in enumerate(solid):
            for q in solid[:i]:
                if math.dist(p, q) < 1.02 * D:
                    dots(c, p, q, R - 0.05, R - 0.05, r=0.022, gap=0.075)
        full = HIGH + 0.5
        if solid:
            edge = max(p[0] for p in solid) + 0.25
            c.polygon([(x0, y0), (edge, y0), (edge, y0 + full), (x0, y0 + full)], fill=tint(ICE, 0.82), color=None, layer=BACK)
        else:
            edge = x0
        wet = []
        if share:
            high = full * AREA
            box = (edge + (0.16 if solid else 0.17), y0 + 0.17, x0 + WIDE - 0.17, y0 + high - 0.17)
            wet = spread(N - cut, box)
            c.polygon([(edge, y0), (x0 + WIDE, y0), (x0 + WIDE, y0 + high), (edge, y0 + high)], fill=tint(WET, 0.86), color=None, layer=BACK)
            c.segment((x0, y0 + full), (x0 + WIDE, y0 + full), color="muted", width=0.7, dash="dashed")
        for p in solid + wet:
            ch.atom(c, p, "O", r=R, show="none")
        n_all.append(len(solid) + len(wet))
        c.path([(x0, y0 + full + 0.5), (x0, y0), (x0 + WIDE, y0), (x0 + WIDE, y0 + full + 0.5)], width=1.3)
        c.text((x0 + WIDE / 2, 0.75), words, size="small")
        c.text((x0 + WIDE / 2, 0.32), f"{N} molecules", size="footnotesize", color=MARK)
    assert n_all == [N] * 3


def spread(n, box, seed=7):
    """n places that fill a box without order: a random start, pushed apart until it is even."""
    rng, (x0, y0, x1, y1) = np.random.default_rng(seed), box
    apart = 1.0 * math.sqrt((x1 - x0) * (y1 - y0) / n / 0.866)
    p = rng.uniform((x0, y0), (x1, y1), (n, 2))
    for _ in range(900):
        d = p[:, None] - p[None]
        r = np.hypot(d[..., 0], d[..., 1]) + np.eye(n) * 9e9
        p += (d / r[..., None] * np.clip(apart - r, 0, None)[..., None]).sum(1) * 0.3
        p = np.clip(p, (x0, y0), (x1, y1))
    r = np.hypot(*(p[:, None] - p[None]).transpose(2, 0, 1)) + np.eye(n) * 9
    assert r.min() > 1.7 * R, r.min()
    return [tuple(q) for q in p]
