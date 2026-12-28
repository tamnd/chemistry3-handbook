"""T6, Chapter 10, section 4. Heat made and heat removed for one grain, against its temperature."""

# names
import math

from _t6 import LINE, MADE, REMOVED, cross, curve, mark, page, plot, root, says, words
from _t6_10 import RISE, grain, part

from chb.figlib import FULL, figure
# end

H = 3.4


@figure("t6-10-lit-in-a-cool-gas", size=(FULL, H), kind="graph",
        alt="Heat against the temperature of the grain from 480 to 760 kelvin, for a gas of 510 kelvin. The red curve of the heat made is S-shaped and levels off at 200 kelvin. The wavy blue line of the heat removed is straight. They cross at 518, 585 and 699 kelvin. Filled marks at the outer two mean that the grain can stay there.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 12.0, 7.3), (480, 760), (0, 230), (500, 550, 600, 650, 700, 750), (0, 50, 100, 150, 200), "temperature of the grain, K", "heat, as kelvin of the gas")
    c.path([at(t, t - 510) for t in range(510, 736, 5)], color=REMOVED, width=1.4)
    c.path([(x + 0.05 * math.sin(0.35 * k), y - 0.07 * math.sin(0.35 * k)) for k in range(901) for x, y in (at(510 + 225 * k / 900, 225 * k / 900),)], color=REMOVED, width=1.2)
    curve(c, at, lambda t: RISE * part(t), 480, 760, colour=MADE, width=2.6)
    roots = [root(lambda t: RISE * part(t) - (t - 510), a, b) for a, b in ((511, 540), (560, 610), (650, 720))]
    for k, t in enumerate(roots):
        if k == 1:
            cross(c, *at(t, t - 510), colour=LINE)
        else:
            mark(c, *at(t, t - 510), LINE, r=0.11)
    words(c, *at(507, 34), "518 K, cool")
    words(c, *at(590, 66), "585 K, cannot stay", pos="right")
    words(c, *at(694, 208), "699 K, lit", pos="left")
    words(c, *at(745, 170), "heat made", colour=MADE)
    words(c, *at(633, 103), "heat removed", pos="right", colour=REMOVED)
    says(c, 13.35, 0.35, "computed for a model grain")
