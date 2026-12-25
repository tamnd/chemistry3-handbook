"""M1, Chapter 13, fig:hrd-side-groups. The repeat units of four polymers with the temperature of the glass transition."""

import math

from _m1_13 import COLD, TEN, brackets, minus, molecules, page, unit, words

from chb.figlib import FULL, figure


FOUR = (("ethene", "polyethylene", -100, 1.7), ("propene", "polypropylene", 0, 4.75), ("styrene", "polystyrene", 95, 7.85), ("methyl-methacrylate", "acrylic glass", 105, 11.0))
assert [t for _, _, t, _ in FOUR] == [next(g[0] for n, g, _ in TEN if n.startswith(p)) for _, p, _, _ in FOUR]


@figure("m1-13-side-groups", size=(FULL, 2.5), kind="structure",
        alt="Four repeat units between brackets. Polyethylene without a side group, minus 100 degrees Celsius. Polypropylene with a methyl group, 0. Polystyrene with a ring, 95. Acrylic glass with a methyl group "
            "and an ester group on the same carbon atom, 105.")
def groups(c):
    page(c, FULL, 2.5)
    for name, plastic, t, x in FOUR:
        wide = name == "methyl-methacrylate"
        left, right = unit(c, molecules.structure(f"structures/{name}.yaml"), (x, 2.55), bond=0.68, n="" if wide else "n")
        if wide:                                             # the ester group reaches far to the right, and so does the bond that leaves the unit
            c.segment(right, (right[0] + 0.95, right[1] - 0.95 * math.tan(math.pi / 6)), color="ink", width=0.8)
            brackets(c, left[0] + 0.42, 1.55, right[0] + 0.7, 4.3)
            x += 0.5
        words(c, x, 1.05, plastic)
        words(c, x, 0.45, minus(t) + " °C", COLD)
