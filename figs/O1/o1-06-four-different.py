"""O1, Chapter 6, fig:mir-four-different. The four neighbours of one carbon atom in 2-bromopropane and in 2-bromobutane."""

import numpy as np
from _o1_06 import CENTRE, OTHER, mid, page, star, tint, words

from chb.figlib import FULL, figure, molecules

GROUPS = {"Br": (r"$\mathrm{Br}$", "#7C2D12"), "H": (r"$\mathrm{H}$", "#475569"), "Me": (r"$\mathrm{CH_3}$", "#1D4ED8"),
          "Et": (r"$\mathrm{CH_2CH_3}$", OTHER)}


def tiles(c, x, y, around):
    """A carbon atom with its four groups, each on a tile. Equal groups have the same colour and an equals sign between them."""
    for (dx, dy), name in zip(((0, 1), (0, -1), (-1, 0), (1, 0)), around):
        tex, col = GROUPS[name]
        w, h = 0.74, 0.29
        u, v = x + 1.42 * dx, y + 0.86 * dy
        c.segment((x + 0.2 * dx, y + 0.2 * dy), (u - w * dx, v - h * dy), color="ink", width=1.0)
        c.rounded_rect(u - w, v - h, u + w, v + h, 0.08, fill=tint(col, 0.86), color=col, width=1.0)
        words(c, u, v, tex, col)
    words(c, x, y, r"$\mathrm{C}$")
    star(c, (x, y), 0.24)


@figure("o1-06-four-different", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Two skeletons with a ring round one carbon atom. In 2-bromopropane this atom has the groups Br, H, CH3 and CH3, so two are equal. In "
            "2-bromobutane it has Br, H, CH3 and CH2CH3, so all four are different.")
def four(c):
    page(c, FULL, 1.95)
    for x, name, n, around, verdict in ((3.3, "2-bromopropane", 2, ("Br", "H", "Me", "Me"), "two are equal"),
                                        (10.15, "2-bromobutane", 3, ("Br", "H", "Me", "Et"), "four are different")):
        mol = molecules.structure("structures/2-bromopropane.yaml" if n == 2 else "structures/2-bromobutane.yaml")
        near = sorted(mol.atoms[j].symbol for j in mol._near(n - 1))
        assert near == ["Br", "C", "C"] and mol.atoms[n - 1].h == 1
        d = mid(c, mol, x - 1.95, 2.55, 0.72)
        star(c, d.atom(n), 0.14)
        tiles(c, x + 1.0, 2.55, around)
        words(c, x - 1.95, 0.95, name)
        words(c, x + 1.0, 0.95, verdict, CENTRE if n == 3 else "ink")
    c.segment((6.62, 0.7), (6.62, 4.4), color="light", width=0.8)
    c.fixed = 0
    assert np.isclose(2.54 * FULL, 13.462)
