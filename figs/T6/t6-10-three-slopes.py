"""T6, Chapter 10, section 3. The line of Arrhenius of the model grain, with its three slopes."""

# names
import math

from _t6 import LINE, curve, mol, page, plot, says, words
from _t6_10 import FILM, PORE, REACT, grain, seen

from chb.figlib import FULL, figure
# end

H = 3.4


@figure("t6-10-three-slopes", size=(FULL, H), kind="graph",
        alt="The logarithm of the observed rate constant against 1000 over the temperature, for one grain. From the right the line climbs with a slope of 80 kilojoules for a mole, bends to 44 in the middle and to about 15 at the left. A dashed straight line shows the reaction without film and pores.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 12.2, 7.4), (1.0, 3.4), (-4, 5), (1.0, 1.5, 2.0, 2.5, 3.0), (-4, -2, 0, 2, 4), "1000 K over the temperature", "rate constant in 1/s, power of ten", tick=lambda v: f"{v:.1f}")
    curve(c, at, lambda x: math.log10(1 / grain(1000 / x)[2]), 1.3, 3.35, colour=REACT, width=1.4, dash="dashed")
    curve(c, at, lambda x: math.log10(seen(1000 / x)), 1.05, 3.35, colour=LINE, width=2.6)
    words(c, *at(2.92, 0.05), ["reaction", "80 kJ/mol"], colour=REACT, pos="right")
    words(c, *at(2.0, -1.0), ["pore", "44 kJ/mol"], colour=PORE, pos="left")
    words(c, *at(1.35, 0.55), ["film", "15 kJ/mol"], colour=FILM)
    words(c, *at(1.75, 3.9), ["without film", "and pores"], pos="right", colour="mutedtext")
    words(c, *at(1.04, -3.4), "hot", pos="right", colour="mutedtext")
    words(c, *at(2.75, -3.4), "cool", pos="left", colour="mutedtext")
    says(c, 13.35, 0.35, "computed for a model grain")
