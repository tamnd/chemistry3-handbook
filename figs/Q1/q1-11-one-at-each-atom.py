"""Q1, Chapter 11, fig:pic-one-at-each-atom. One electron at each atom, on the plane of two electrons, at 4 bohr."""

from _q1_11 import INK, NARROW, SECOND, figure, molecule, page, pair, plane, text

H = 3.3
F = pair(4.0, 1, 0)
TOP = F(2, -2)
assert F(2, 2) / TOP < 0.04                                        # the corners with both electrons at one atom


@figure("q1-11-one-at-each-atom", size=(NARROW, H), kind="graph",
        alt="The same square plane with electron 1 to the right and electron 2 upwards. Only two hills are left: at the upper left, where electron 1 is at A and electron 2 at B, and at the lower right, the other way round. The dashed diagonal runs through empty land.")
def two(c):
    page(c, NARROW, H)
    k, x, y = 0.68, 6.4, 4.5
    plane(c, (x, y), k, F, [TOP * v for v in (0.05, 0.1, 0.2, 0.4, 0.7)])
    r = 4.6 * k
    c.segment((x - r, y - r), (x + r, y + r), color=INK, width=0.7, dash="dashed")
    text(c, x, y - r - 0.7, "place of electron 1", gap=0, size="small")
    text(c, 0.1, y - 0.6, "place of", gap=0, pos="right", size="small")
    text(c, 0.1, y - 1.0, "electron 2", gap=0, pos="right", size="small")
    for px, t, a, b in ((1.25, 1, "1 at A, 2 at B", ((1,), (2,))), (11.2, -1, "2 at A, 1 at B", ((2,), (1,)))):
        molecule(c, px, y + t * 2 * k, 1.15, 0.55, *b, names=False)
        text(c, px, y + t * 2 * k - 0.85, a, gap=0)
        c.arrow((px + t * 0.98, y + t * 2 * k + 0.36), (x - t * 3.05 * k, y + t * 2 * k + 0.24), color=SECOND, width=0.9)
