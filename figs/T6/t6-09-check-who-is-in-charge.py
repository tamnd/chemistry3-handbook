"""T6, Chapter 9, section 6, check question. Three lines of Arrhenius for three beads of the same catalyst."""

# names
import math

from _t6 import REAL, TANK, TUBE, mol, page, plot, ring, says, words
from _t6_09 import ten

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("t6-09-check-who-is-in-charge", size=(FULL, H), kind="graph",
        alt="The observed rate, with powers of ten, against 1000 over the temperature from 2.8 to 3.3. Three straight lines with open rings. P is the steepest, with 82 kilojoules per mole. Q has 41. R is nearly flat, with 9.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (2.2, 1.65, 9.6, 5.9), (2.8, 3.3), (-2, 1), (2.8, 2.9, 3.0, 3.1, 3.2, 3.3), range(-2, 2), "1000 K / T", "observed rate in 1/s", ytick=ten, grid=True)
    for name, e, v, colour in (("P", 82, 0.8, REAL), ("Q", 41, -0.6, TUBE), ("R", 9, -0.15, TANK)):
        f = lambda u, e=e, v=v: v - e / 8.314 / math.log(10) * (u - 2.85)
        c.path([at(2.82, f(2.82)), at(3.28, f(3.28))], color=colour, width=1.8)
        for u in (2.85, 2.95, 3.05, 3.15, 3.25):
            ring(c, *at(u, f(u)), colour=colour)
        words(c, 9.95, at(0, f(3.28))[1], f"{name}: {e} kJ/mol", pos="right", colour=colour)
    says(c, 13.35, 0.4, "invented")
