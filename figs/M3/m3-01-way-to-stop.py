"""M3, Chapter 1, Section 1. The mean force against the way of stopping."""

# names
from _m3 import METAL, mark, page, powers, says, words
from _m3_01 import force

from chb.figlib import FULL, figure
# end

H = 2.6


@figure("m3-01-way-to-stop", size=(FULL, H), kind="graph", aspect="auto",
        alt="A straight falling line on paper with powers of ten on both axes. Stone with half a millimetre is at 3700 newtons, wood with one and a half millimetres at 1200 newtons, a carpet with ten millimetres at 190 newtons.")
def draw(c):
    page(c, FULL, H)
    at = powers(c, (1.9, 1.35, 12.7, 5.7), (0.1, 100), (10, 1e5), [(-1, "0.1"), (0, "1"), (1, "10"), (2, "100")], [(1, "10"), (2, "100"), (3, "1000"), (4, "10 000"), (5, "100 000")],
                "way of stopping in mm", "mean force in N")
    c.path([at(0.1, force(0.1)), at(100, force(100))], color=METAL, width=2.0)
    for d, name in ((0.5, "stone, 0.5 mm: 3700 N"), (1.5, "wood, 1.5 mm: 1200 N"), (10, "carpet, 10 mm: 190 N")):
        x, y = at(d, force(d))
        mark(c, x, y)
        words(c, x + 0.15, y + 0.27, name, pos="right", gap=1)
    x, y = at(0.1, 1.863)[0], at(1, 1.863 * 10)[1]
    words(c, 6.0, 2.0, ["ten times the way,", "a tenth of the force"], colour="mutedtext")
    says(c, 13.35, 0.25, "model, 190 g from 1.0 m")
