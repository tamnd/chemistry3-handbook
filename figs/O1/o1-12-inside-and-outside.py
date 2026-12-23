"""O1, Chapter 12, fig:rad-inside-outside. The hydrogens of propane and of 2-methylpropane by their kind."""

from _o1_12 import KIND, hydrogens, page, put, skeletal, spots, words

from chb.figlib import FULL, figure

H = 2.7


@figure("o1-12-inside-and-outside", size=(FULL, H), aspect="auto", kind="structure",
        alt="Propane with all its hydrogens: six on the two end carbons, two on the middle carbon. 2-Methylpropane: nine on the three outer "
            "carbons, one on the middle carbon. The primary hydrogens have blue spots, the secondary ones green spots, the tertiary one a "
            "brown spot.")
def inside_and_outside(c):
    page(c, FULL, H)
    for name, x, y, lines in (("propane", 1.2, 3.8, (("primary", 6), ("secondary", 2))), ("2-methylpropane", 8.1, 3.9, (("primary", 9), ("tertiary", 1)))):
        n = len(skeletal(c.__class__(), name).at)
        d = put(c, lambda cc, p: skeletal(cc, name, p, bond=1.15, h=tuple(range(1, n + 1)), letters="all"), x, y)
        spots(c, d)
        count = {}
        for *_, kind in hydrogens(d):
            count[kind] = count.get(kind, 0) + 1
        assert count == dict(lines), count
        m = (d.box[0] + d.box[2]) / 2
        words(c, m, 1.15, name)
        for (kind, k), dx in zip(lines, (-1.35, 1.35)):
            c.circle((m + dx - 1.0, 0.5), 0.15, fill=KIND[kind], color=None)
            words(c, m + dx - 0.72, 0.5, f"{k} {kind}", pos="right")
