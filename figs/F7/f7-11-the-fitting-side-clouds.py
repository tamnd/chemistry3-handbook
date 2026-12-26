"""F7, Chapter 11, fig:oct-fitting-side. The orbital xy and the combination of side clouds that fits it."""

from _f7_11 import FLAT4, axes, d_cloud, p_cloud, page, paint, sticks

from chb.figlib import FULL, figure


def way(p):
    """The plus half of the side cloud lies beside the plus lobe: along y for a ligand on x, and along x for a ligand on y."""
    return (p[1], p[0], 0)


@figure("f7-11-the-fitting-side-clouds", size=(FULL, 2.7), kind="orbital",
        alt="Left: the clover leaf xy with four ligands in its plane. Each ligand has a cloud with two lobes across its bond. Right: the same from above. The plus lobe of each side cloud lies beside a plus lobe of the clover leaf, and the minus lobe beside a minus lobe.")
def two(c):
    page(c, FULL, 2.7)
    for v in ((28, 42, 1.65, (3.5, 3.5)), (90, 90, 1.65, (10.0, 3.5))):
        parts = axes(c, v, 1.55, names="xyz" if v[1] < 90 else "xy", off=0.22)
        parts += sticks(c, v, FLAT4, metal=False) + d_cloud(c, v, "xy", 0.86)
        for p in FLAT4:
            parts += p_cloud(c, v, tuple(1.25 * a for a in p), way(p), 0.56, 1, 0.36, "small")
        paint(parts)
    c.text((10.0, 0.3), "seen from above", size="small", color="mutedtext")
