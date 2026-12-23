"""S14, Chapter 7, fig:rng-three-views. Benzene as a liquid in a closed bottle, as flat molecules, and in two drawings."""

from _s14_07 import both_ways, bottle, ring

from chb.figlib import FULL, figure, models, molecules
from chb.figlib import chem as ch

BENZENE = molecules.structure("structures/benzene.yaml")
PLACES = ((2.9, 6.9, 15, 60, 0.95), (7.1, 6.6, 40, -25, 0.95), (3.0, 3.5, 70, 15, 0.95), (7.2, 3.3, 5, -75, 0.95))


@figure("s14-07-three-views-ring", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of benzene. What you see: a clear liquid in a closed bottle. What the particles do: four flat molecules with six carbon and six "
            "hydrogen atoms each, seen from four sides. What the symbols say: two rings with three double lines each, at different sides, with "
            "an arrow with two tips between them, and the formula C6H6.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    bottle(see, 5.0, 2.2, 3.8, 7.0)
    see.text((5, 1.2), "a clear liquid")
    for x, y, turn, tilt, scale in PLACES:
        models.molecule(do, BENZENE, turn=turn, tilt=tilt, scale=scale * 0.8, at=(x, y))
        do.fixed = None
    do.text((5, 1.2), "flat rings")
    for x, kind in ((2.45, "a"), (7.55, "b")):
        ring(symbols, (x, 5.8), 1.65, double=kind)
    both_ways(symbols, (4.3, 5.8), (5.7, 5.8))
    symbols.label((5, 1.2), r"\mathrm{C_6H_6}", pos="center")
