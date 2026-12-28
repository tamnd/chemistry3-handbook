"""M2, Chapter 7, fig:rtb-settles. The energy that one atom of a ring wins, against the number of atoms, with one electron from each atom."""

from _m2_bands import (
    ANTI,
    BAND,
    BOND,
    FULL,
    STRUT,
    figure,
    for_each,
    math,
    page,
    pl,
    ring,
)

LIMIT = 4 / math.pi
WIN = {n: -for_each(ring(n)) for n in range(4, 41, 2)}
assert all((WIN[n] > LIMIT) == (n % 4 == 2) for n in WIN)
assert abs(WIN[14] / LIMIT - 1) < 0.01 < abs(WIN[10] / LIMIT - 1) and abs(WIN[20] / LIMIT - 1) < 0.01 < abs(WIN[16] / LIMIT - 1)


@figure("m2-07-energy-for-each-atom", size=(FULL, 2.9), kind="graph",
        alt="A graph of the energy won by each atom in units of beta against the number of atoms in the ring, from 4 to 40. The rings with 6, 10, 14 and so on lie above a "
            "dashed line at 1.273 and come down to it. The rings with 4, 8, 12 and so on lie below it and climb. From about twenty atoms on both rows hug the line.")
def settles(c):
    page(c, FULL, 2.9)
    f = pl.Frame(c, (0, 42), (0.95, 1.4), box=(1.6, 1.15, 12.6, 6.6))
    f.axes(x="", y=r"$(\alpha - E)/|\beta|$ for each atom", xticks=[0, 10, 20, 30, 40], yticks=[1.0, 1.1, 1.2, 1.3, 1.4])
    c.segment(f(0, LIMIT), f(42, LIMIT), color=BAND, width=1.2, dash="dashed")
    for rest, ink in ((2, BOND), (0, ANTI)):
        ns = [n for n in WIN if n % 4 == rest]
        c.path([f(n, WIN[n]) for n in ns], color=ink, width=0.8)
        for n in ns:
            c.point(f(n, WIN[n]), color=ink, r=2.2)
    c.text(f(6, WIN[6]), STRUT + "6, 10, 14, \\ldots\\ atoms", pos="right", color=BOND, gap=6)
    c.text(f(8.6, 1.17), STRUT + "4, 8, 12, \\ldots\\ atoms", pos="right", color=ANTI, gap=6)
    c.label(f(35, 1.315), r"4/\pi = 1.273", pos="center", color=BAND)
    c.path([f(35, 1.302), f(35, LIMIT + 0.006)], color=BAND, width=0.8, arrow="->")
    c.text((7.1, 0.3), STRUT + "atoms in the ring", gap=0)
