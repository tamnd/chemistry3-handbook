"""B1, Chapter 6, fig:hbn-protons. The last histidine of a β chain and the side chain of Asp 94, from 2DN2 and 2DN1, on one scale."""

import numpy as np
from _b1 import MINUS, PLUS, page
from _b1_06 import atoms, words
from _b1_06_space import sticks
from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.75
K = 0.40                        # cm for 1 Å


def pair(entry):
    """The side chains of His 146 and Asp 94 of chain B, the nearest N and O, and their distance."""
    his, asp = ([(a, p) for _, _, a, p in atoms("contacts", entry, "B", r, n) if a not in ("N", "C", "O", "OXT")] for r, n in (("HIS", 146), ("ASP", 94)))
    d, n, o = min(((np.linalg.norm(p - q), p, q) for a, p in his for b, q in asp if a[0] == "N" and b[0] == "O"), key=lambda e: e[0])
    return his, asp, n, o, d


@figure("b1-06-where-protons-sit", size=(FULL, H), kind="molecule-3d",
        alt="Two drawings. Left, T: the ring of a histidine with a plus sign lies beside a side chain with a minus sign, 2.6 angstrom apart, joined by a dashed line. Right, R: the same two side chains lie 12.3 angstrom apart, and the histidine has no plus sign.")
def f(c):
    page(c, FULL, H)
    for entry, x0, name, want in (("2DN2", 2.6, "T, without oxygen", 2.6), ("2DN1", 9.4, "R, with oxygen", 12.3)):
        his, asp, n, o, d = pair(entry)
        assert abs(d - want) < 0.06
        x = (n - o) / d
        ring = np.mean([p for a, p in his if a not in ("CA", "CB")], axis=0)
        y = np.array([p - ring for _, p in his])
        y = y - np.outer(y @ x, x)
        y = np.linalg.svd(y)[2][0]                          # the widest direction of the ring across the line
        if np.dot(dict(his)["CB"] - ring, y) < 0:
            y = -y
        z = np.cross(x, y)
        mid = (n + o) / 2

        def at(p, x0=x0, mid=mid, x=x, y=y, z=z):
            return np.array([x0 + K * np.dot(p - mid, x), 3.7 + K * np.dot(p - mid, y), K * np.dot(p - mid, z)])

        c.segment(at(o)[:2], at(n)[:2], color="ink", width=1.0, dash="dashed")
        sticks(c, asp, at, "#374151", 2.0, 0.16)
        sticks(c, his, at, "#374151", 2.0, 0.16)
        words(c, at(mid)[:2], f"{d:.1f} Å", "above", "ink", gap=5)
        for signs, q, colour in (("minus", at(o)[:2] + [-0.1, -0.7], MINUS), *((("plus", at(n)[:2] + [0.1, -0.7], PLUS),) if entry == "2DN2" else ())):
            c.circle(q, 0.24, fill="white", color=colour, width=1.2)
            c.segment(q - [0.12, 0], q + [0.12, 0], color=colour, width=1.5)
            if signs == "plus":
                c.segment(q - [0, 0.12], q + [0, 0.12], color=colour, width=1.5)
        words(c, (at(asp[0][1])[0], 1.35), "Asp 94", "center")
        words(c, (at(his[0][1])[0] + 0.3, 1.35), "His 146", "center")
        words(c, (x0, 0.5), name, "center", "ink")
    c.segment((5.6, 0.8), (5.6, 6.6), color="light", width=0.8)
