"""F7, Chapter 11, fig:oct-side-clouds. Twelve clouds across the bonds, and one ligand from near by."""

from _f7_11 import AXIS, SIX, arrow3, ball, balls, edges, p_cloud, page, paint, spot3, sticks

from chb.figlib import FULL, figure

WAYS = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}


@figure("f7-11-clouds-from-the-side", size=(FULL, 2.75), kind="orbital",
        alt="Left: six balls on the corners of an octahedron. Each has two arrows across its bond. The arrows along x are orange, those along y are green and those along z are blue, four of each colour. Right: one ligand on the bond to the metal, with two clouds of two lobes each, which stand across the bond and at right angles to each other.")
def twelve(c):
    page(c, FULL, 2.75)
    v = (28, 20, 1.95, (3.9, 3.45))
    parts = edges(c, v) + sticks(c, v) + balls(c, v, r=0.1)
    for p in SIX:
        for n, w in WAYS.items():
            if sum(a * b for a, b in zip(p, w, strict=True)) == 0:
                parts += arrow3(c, v, tuple(a - 0.27 * b for a, b in zip(p, w, strict=True)), tuple(0.56 * b for b in w), AXIS[n], width=1.7, lift=0.3)
    paint(parts)
    for k, n in enumerate("xyz"):
        c.arrow((7.0, 4.7 - 0.6 * k), (7.6, 4.7 - 0.6 * k), color=AXIS[n], width=1.7)
        c.label((7.85, 4.7 - 0.6 * k), n, pos="center", size="small", color=AXIS[n])
    v = (28, 20, 1.6, (10.9, 3.3))
    paint([(-9, lambda: c.segment(spot3((0, -1.5, 0), v)[0], spot3((0, 0, 0), v)[0], color="#94A3B8", width=2.2))]
          + p_cloud(c, v, (0, 0, 0), (0, 0, 1), 1.05, size="small") + p_cloud(c, v, (0, 0, 0), (1, 0, 0), 1.05, size="small")
          + ball(c, v, (0, -1.5, 0), 0.16, fill="#475569", edge="#1E293B"))
    c.text((spot3((0, -1.5, 0), v)[0][0], 2.15), "metal", size="small", color="mutedtext")
    c.text((10.9, 0.6), "one ligand", size="small", color="mutedtext")
