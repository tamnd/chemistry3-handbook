"""B1, Chapter 4, fig:pep-helix-atoms. The helix of ubiquitin, residues 23 to 34: atoms with their hydrogen bonds, and a ribbon."""

import numpy as np
from _b1 import STRUT, page
from _b1_04 import backbone, dots, ribbon, turned, upright
from chb.figlib import FULL, elements, figure

COLOURS = "real"
FIRST, LAST = 23, 34


def helix():
    """The backbone atoms with the computed H of each N, the axis up: {(residue, atom): place}. The amino end is below."""
    a, _ = backbone()
    keys, at = [], []
    for i in range(FIRST, LAST + 1):
        for k in ("N", "CA", "C", "O"):
            keys.append((i, k))
            at.append(a[i][k])
        u, v = a[i - 1]["C"] - a[i]["N"], a[i]["CA"] - a[i]["N"]
        d = u / np.linalg.norm(u) + v / np.linalg.norm(v)
        keys.append((i, "H"))
        at.append(a[i]["N"] - 1.01 * d / np.linalg.norm(d))
    p = np.array(at)
    ca = np.array([a[i]["CA"] for i in range(FIRST, LAST + 1)])
    m = np.array([ca[k] - 2 * ca[k + 1] + ca[k + 2] for k in range(len(ca) - 2)])          # these point to the axis
    axis = np.mean([np.cross(m[k], m[k + 1]) for k in range(len(m) - 1)], axis=0)
    axis = axis * np.sign(axis @ (ca[-1] - ca[0]))
    mid = (ca.max(axis=0) + ca.min(axis=0)) / 2
    q = upright(p - mid, axis)
    q[:, 1] -= (q[:, 1].max() + q[:, 1].min()) / 2
    q[:, [0, 2]] -= q[[k for k, (_, n) in enumerate(keys) if n == "CA"]][:, [0, 2]].mean(axis=0)
    return dict(zip(keys, q))


def sticks(c, at, pairs, holds, x, y, turn, s):
    """Balls, sticks and dotted hydrogen bonds from back to front, seen from far away, so that a high molecule keeps its shape."""
    p = dict(zip(at, turned(list(at.values()), turn)))
    size = {k: s * (0.25 if k[1] == "H" else 0.37) for k in at}
    parts = [(p[k][2], 0, k, None, 0) for k in at] + [((p[a][2] + p[b][2]) / 2, 1, a, b, n) for a, b, n in [*pairs, *((a, b, 0) for a, b in holds)]]
    on = {k: np.array([x + s * q[0], y + s * q[1]]) for k, q in p.items()}
    for _, line, a, b, n in sorted(parts, key=lambda t: t[:3]):
        if not line:
            elements.atom(c, on[a], a[1][0], size[a], "none")
        elif n == 0:
            dots(c, on[a], on[b], r=0.04, step=0.115, start=0.16)
        else:
            d = p[b] - p[a]
            far = np.linalg.norm(d)
            u, v = on[a] + d[:2] * size[a] / far, on[b] - d[:2] * size[b] / far
            m = np.array([-(v - u)[1], (v - u)[0]]) / (np.linalg.norm(v - u) or 1) * 0.035
            for k in range(n):
                c.segment(u + (2 * k - n + 1) * m, v + (2 * k - n + 1) * m, color="ink", width=1.2)


@figure("b1-04-helix-from-atoms", size=(FULL, 3.6), kind="molecule-3d",
        alt="Left, the backbone of a helix as balls and sticks, about three turns high. Eight dotted lines run almost upright, each from the oxygen of a C=O below to the hydrogen "
            "of an N-H one turn above. Right, the same helix as a violet band that winds up from the amino end below to the acid end above.")
def draw(c):
    page(c, FULL, 3.6)
    at = helix()
    pairs = [((i, "C"), (i, "O"), 2) for i in range(FIRST, LAST + 1)] + [((i, b), (i, d), 1) for i in range(FIRST, LAST + 1)
                                                                        for b, d in (("N", "CA"), ("CA", "C"), ("N", "H"))]
    pairs += [((i, "C"), (i + 1, "N"), 1) for i in range(FIRST, LAST)]
    s, x, y = 0.4, 3.9, 4.6
    holds = [(i, i + 4) for i in range(FIRST, LAST - 3)]
    assert len(holds) == 8 and all(np.linalg.norm(at[i, "O"] - at[k, "N"]) < 3.4 for i, k in holds)
    sticks(c, at, pairs, [((i, "O"), (k, "H")) for i, k in holds], x, y, 20, s)
    ribbon(c, [at[i, "CA"] for i in range(FIRST, LAST + 1)], [at[i, "O"] for i in range(FIRST, LAST + 1)], 9.8, y, 20, 0, s, wide=2.4)
    c.text((x, 0.3), STRUT + "atoms", color="mutedtext")
    c.text((9.8, 0.3), STRUT + "ribbon", color="mutedtext")
    c.text((6.85, 1.2), STRUT + "amino end, 23", color="mutedtext")
    c.text((6.85, 7.9), STRUT + "acid end, 34", color="mutedtext")
