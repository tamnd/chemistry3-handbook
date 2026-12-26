"""F7, Chapter 11, fig:oct-opposite-pairs. The three combinations of the row t1u, each with its p orbital."""

from _f7_11 import edges, p_cloud, page, paint, pattern, signs, sticks

from chb.figlib import FULL, figure

WAY = {"pz": (0, 0, 1), "px": (1, 0, 0), "py": (0, 1, 0)}


@figure("f7-11-three-opposite-pairs", size=(FULL, 2.2), kind="orbital",
        alt="Three octahedra. In the first one the upper ligand has plus, the lower one minus, and the p orbital between them lies along z. In the second one the two ligands on x have opposite signs around the p orbital along x. In the third one the same happens along y. The four other ligands are small open rings.")
def three(c):
    page(c, FULL, 2.2)
    for k, (n, way) in enumerate(WAY.items()):
        v = (28, 20, 1.5, (2.3 + 4.43 * k, 3.15))
        paint(edges(c, v) + sticks(c, v, metal=False) + signs(c, v, pattern(n), 0.27, top=1, size="small") + p_cloud(c, v, (0, 0, 0), way, 0.66, size="small"))
        c.label((v[3][0], 0.45), r"\mathrm{p}_" + n[1], pos="center")
