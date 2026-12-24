"""B1, Chapter 4, fig:pep-flat-six. Six atoms of the link between residues 24 and 25 of ubiquitin, face on and from the edge."""

import numpy as np
from _b1 import STRUT, page, tint
from _b1_03 import balls
from _b1_04 import OPEN, backbone
from chb.figlib import FULL, figure

COLOURS = "real"
BONDS = [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1), (3, 5, 1)]


def six():
    """CA, C, O of 24 and N, H, CA of 25, in the plane of the page, and the largest distance from that plane in Å. The H is computed: 1.01 Å from N,
    on the line that halves the outer angle at N."""
    a, name = backbone()
    assert (name[24], name[25]) == ("Glu", "Asn")
    n, u, v = a[25]["N"], a[24]["C"] - a[25]["N"], a[25]["CA"] - a[25]["N"]
    d = u / np.linalg.norm(u) + v / np.linalg.norm(v)
    p = np.array([a[24]["CA"], a[24]["C"], a[24]["O"], n, n - 1.01 * d / np.linalg.norm(d), a[25]["CA"]])
    p = p - p.mean(axis=0)
    _, _, axes = np.linalg.svd(p)
    x = p[5] - p[0]
    x = x - (x @ axes[2]) * axes[2]
    x /= np.linalg.norm(x)
    z = axes[2]
    y = np.cross(z, x)
    if p[2] @ y < 0:
        y, z = -y, -z
    q = p @ np.stack([x, y, z], axis=1)
    return q, float(abs(q[:, 2]).max())


@figure("b1-04-flat-six", size=(FULL, 2.45), kind="molecule-3d",
        alt="Six balls: carbon, carbon, oxygen, nitrogen, hydrogen and carbon. On the left they lie on a pale card with the shape of a diamond, the two alpha carbons "
            "at two opposite corners, the oxygen near the upper corner and the hydrogen near the lower one. On the right the same model is seen from "
            "the edge, and all balls lie on one line.")
def draw(c):
    page(c, FULL, 2.45)
    q, off = six()
    assert off < 0.1, off
    s = 1.22
    x, y = 3.6, 3.2
    m = (q[0] + q[5]) / 2
    corners = [q[0], m + [-0.28, 2.05, 0], q[5], m + [0.28, -2.05, 0]]
    c.polygon([(x + s * p[0], y + s * p[1]) for p in corners], fill=tint(OPEN, 0.86), color=OPEN, width=0.9)
    atoms = [(e, *p) for e, p in zip(("C", "C", "O", "N", "H", "C"), q)]
    at = balls(c, atoms, BONDS, x, y, scale=s)
    for i, side in ((0, "left"), (5, "right")):
        c.label((at[i][0] + (-0.45 if i == 0 else 0.45), at[i][1]), r"\mathrm{C}_\alpha", pos=side, gap=1)
    u, v = 10.1, 3.2
    c.segment((u - s * 2.25, v), (u + s * 2.25, v), color=tint(OPEN, 0.45), width=4.0)
    balls(c, atoms, BONDS, u, v, tilt=90, scale=s)
    c.text((x, 0.3), STRUT + "from above", color="mutedtext")
    c.text((u, 0.3), STRUT + "from the edge", color="mutedtext")
    assert np.isclose(np.linalg.norm(q[5] - q[0]), 3.8, atol=0.05)
