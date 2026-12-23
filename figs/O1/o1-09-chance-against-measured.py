"""O1, Chapter 9, fig:eli-chance. The inner and the outer part of the alkene from 2-bromo-2-methylbutane: chance, E2 and E1."""

from _o1_09 import CENTRE, OUT, SHARES, page, put_sk, tint, words

from chb.figlib import FULL, figure

ROWS = (("chance", "2 hydrogens of 8", 25.0), ("with ethoxide", "E2", SHARES["E2"]), ("without a base", "E1", SHARES["E1"]))


@figure("o1-09-chance-against-measured", size=(FULL, 2.5), kind="graph",
        alt="Above, 2-methylbut-2-ene on the left and 2-methylbut-1-ene on the right. Below, three bars from 0 to 100 percent, each split into the inner and "
            "the outer part. Chance: 25 and 75. With ethoxide, E2: 71 and 29. Without a base, E1: 82 and 18.")
def chance(c):
    page(c, FULL, 2.5)
    x0, x1 = 4.3, 12.9
    put_sk(c, "2-methylbut-2-ene", 5.2, 5.3, 0.62)
    words(c, 4.9, 4.2, "from the 2 inner hydrogens", CENTRE, "right")
    put_sk(c, "2-methylbut-1-ene", 10.6, 5.3, 0.62)
    words(c, x1, 4.2, "from the 6 outer ones", OUT, "left")
    for k, (name, way, s) in enumerate(ROWS):
        y = 3.3 - 1.15 * k
        m = x0 + (x1 - x0) * s / 100
        c.polygon([(x0, y - 0.38), (m, y - 0.38), (m, y + 0.38), (x0, y + 0.38)], fill=tint(CENTRE, 0.6), color="ink", width=0.8)
        c.polygon([(m, y - 0.38), (x1, y - 0.38), (x1, y + 0.38), (m, y + 0.38)], fill=tint(OUT, 0.7), color="ink", width=0.8)
        words(c, (x0 + m) / 2, y, r"%.0f \%%" % s)
        words(c, (x1 + m) / 2, y, r"%.0f \%%" % (100 - s))
        words(c, 0.2, y, name, "ink", "right")
        words(c, x0 - 0.2, y, way if k else "", "mutedtext", "left")
    words(c, 1.5, y + 2.3, "(2 of 8)", "mutedtext", "right")
