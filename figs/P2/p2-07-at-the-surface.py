"""P2, Chapter 7, fig:cat-at-the-surface. Cubes of 4, 8 and 16 atoms on an edge, cut open: how many of the atoms lie at the surface."""

from _p2_07 import MARK

from chb.figlib import FULL, figure

EDGES = (4, 8, 16)


def outside(n):
    """The part of the n^3 atoms of a cube that lies in one of its faces."""
    return 1 - (n - 2) ** 3 / n ** 3


assert [round(100 * outside(n)) for n in EDGES] == [88, 58, 33]
assert round(1 / outside(130)) == 22                    # one atom in 22 needs 130 atoms on an edge


@figure("p2-07-at-the-surface", size=(FULL, 2.3), kind="particles",
        alt="Three square slices through cubes of atoms, with 4, 8 and 16 atoms on an edge. The atoms at the rim are dark. In the whole cube 88, 58 and 33 "
            "percent of the atoms lie at the surface.")
def at_the_surface(c):
    x = 0.0
    for n in EDGES:
        for i in range(n):
            for j in range(n):
                rim = i in (0, n - 1) or j in (0, n - 1)
                c.circle((x + i, j + (16 - n) / 2), 0.47, color="muted", width=0.3, fill=MARK if rim else "light")
        mid = x + (n - 1) / 2
        c.text((mid, -1.6), f"{n ** 3} atoms", pos="center")
        c.text((mid, -3.2), f"{100 * outside(n):.0f} \\% at the surface", pos="center", color=MARK)
        x += n + 10
