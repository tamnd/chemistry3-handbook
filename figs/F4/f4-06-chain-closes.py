"""F4, Chapter 6, fig:dep-closes. The chain of D-glucose bends round, and the O of carbon 5 meets carbon 1."""

import numpy as np
from _f4_06 import INNER, SIX, clear, group, haworth, page, ring_groups

from chb.figlib import FULL, figure

PATH, RING = "structures/beta-d-glucose.yaml", (7, 6, 5, 4, 3, 2)


@figure("f4-06-chain-closes", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="At the left the bent chain of D-glucose. Carbon 1, with H and a double bond to O, stands near the OH of carbon 5. A "
            "dashed line joins them. At the right the closed ring of beta-D-glucose: the O of carbon 5 is bonded to carbon 1, and "
            "the old double-bond O is now an OH group.")
def chain_closes(c):
    page(c, FULL, 2.1, low=0.0)
    o, size = np.array([3.3, 2.95]), 1.3
    full = ring_groups(PATH, RING)
    p = [o + size * np.array(q) for q in SIX]
    for a, b, w in ((1, 2, "t"), (2, 3, "f"), (4, 3, "t"), (5, 4, "-")):
        if w == "f":
            c.segment(p[a], p[b], width=3.4)
        elif w == "t":
            d = (p[b] - p[a]) / np.linalg.norm(p[b] - p[a])
            n = 0.06 * np.array([-d[1], d[0]])
            c.path([p[a], p[b] + n, p[b] - n], closed=True, fill="ink", width=0.2)
        else:
            c.segment(p[a], p[b], width=1.0)
    for k in (2, 3, 4):
        for way, name in full[k].items():
            s = 1 if way == "up" else -1
            q = p[k] + (0, (INNER if s > 0 and k != 4 else 0.72) * s)
            box = group(c, q, name, "left" if k == 4 else "right")
            c.segment(p[k], q - (0, s * clear(q, p[k], box)), width=1.0)
    q = p[5] + (0, 0.72)
    c.segment(p[5], q - (0, clear(q, p[5], group(c, q, "CH2OH"))), width=1.0)
    q = p[5] + np.array([0.95, 0.0])
    c.segment(p[5], q - (clear(q, p[5], group(c, q, "OH", color="accent")), 0), width=1.0)
    oh = q
    q = p[5] - (0, INNER)
    c.segment(p[5], q + (0, clear(q, p[5], group(c, q, "H"))), width=1.0)
    q = p[1] + np.array([0.55, 0.62])
    box = group(c, q, "O")
    d = (q - p[1]) / np.linalg.norm(q - p[1])
    n = 0.045 * np.array([-d[1], d[0]])
    for s in (1, -1):
        c.segment(p[1] + s * n, q - clear(q, p[1], box) * d + s * n, width=1.0)
    q = p[1] + (0.35, -0.65)
    c.segment(p[1], q - clear(q, p[1], group(c, q, "H")) * (q - p[1]) / np.linalg.norm(q - p[1]), width=1.0)
    c.segment(oh + (0.33, -0.14), p[1] + (-0.05, 0.08), color="accent", width=1.4, dash="dashed")
    c.text(p[1] + (-0.34, 0), "1", color="accent")
    c.text(p[5] + (0.2, -0.22), "5", color="accent")
    c.arrow((6.2, 2.95), (7.0, 2.95), color="muted")
    haworth(c, (10.2, 2.95), full, size=1.3, numbers={1: "1", 5: "5"})
    c.text((3.3, 0.4), "the chain, bent round", color="mutedtext")
    c.text((10.2, 0.4), "the ring", color="mutedtext")
