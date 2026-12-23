"""Q1, Chapter 10, fig:ion-maps. The maps of the sum and of the difference at 131.9 pm, with the same lines."""

from _q1_10 import BEST, FULL, INK, ION, cloud_map, cut, figure, math, page, proton, scale_bar, text

H = 2.75
K = 0.66
assert round(BEST * ION.BOHR, 1) == 131.9 and cut(ION.cloud("difference", BEST), 0) < 1e-12
assert math.isclose(cut(ION.cloud("sum", BEST), 0), 0.036, abs_tol=5e-4)


@figure("q1-10-maps-of-sum-and-difference", size=(FULL, H), kind="graph",
        alt="Two maps of lines of equal density. Left, the sum: outer lines go round both protons in one oval, and only the innermost lines are separate rings. Right, the difference: every line is a loop round one proton only, and a dashed line stands in the empty middle.")
def maps(c):
    page(c, FULL, H)
    y = 3.6
    for x, kind in ((3.4, "sum"), (10.05, "difference")):
        cloud_map(c, (x, y), K, ION.cloud(kind, BEST), box=(-5, 5, -4.2, 4.2))
        for s, n in ((-1, "A"), (1, "B")):
            proton(c, x + s * K * BEST / 2, y, 0.1)
            text(c, x + s * K * BEST / 2, y - 0.1, n, pos="below", gap=1)
        text(c, x, 0.55, "the " + kind, size="small")
    c.segment((10.05, y - 2.4), (10.05, y + 2.6), color=INK, width=0.9, dash="dashed")
    text(c, 10.05, y + 2.65, "no density here", pos="above", gap=1)
    scale_bar(c, 6.08, 1.0, K)
