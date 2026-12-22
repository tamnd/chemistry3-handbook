"""P2, Chapter 5, fig:far-water-in-two-jars. Much water or little water: the vapour above it is the same."""

from _p2_05 import BACKWARD, WATER, constant

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import chem as ch

VAPORIZE = ((1, "H2O(g)"), (-1, "H2O(l)"))
assert f"{constant(VAPORIZE):.4f}" == "0.0316"


@figure("p2-05-water-in-two-jars", size=(WIDE, 2.3), kind="particles",
        alt="Two closed jars at 25 degrees Celsius. One has little water at the bottom, the other is more than half full. The gas "
            "above has the same crowd of water molecules in both, and both gauges read 3.17 kilopascals.")
def water_in_two_jars(c):
    top, w = 5.0, 5.2
    each = 1.45                                        # molecules for a unit of area in the gas
    for x, level in ((0, 0.7), (7.6, 2.9)):
        c.path([(x, level), (x, 0), (x + w, 0), (x + w, level)], closed=True, color=None, fill=tint(WATER, 0.72), layer=BACK)
        c.segment((x, level), (x + w, level), color=WATER, width=0.8)
        c.path([(x, 0), (x + w, 0), (x + w, top), (x, top)], closed=True, width=1.1)
        n = round(each * (top - level) * w / 4.0)
        ch.fill(c, ch.Vessel((x + 0.15, level + 0.15, x + w - 0.15, top - 0.15)), {"H2O": n}, r=0.26, seed=3, gap=0.25)
        for u in (0.8, 1.0):                           # as many molecules leave the water in each second as come back
            up = u == 0.8
            ends = (x + u * w / 4.5 + 1.2, level - 0.4), (x + u * w / 4.5 + 1.2, level + 0.35)
            c.arrow(*(ends if up else ends[::-1]), color="accent" if up else BACKWARD, width=0.8)
        c.text((x + w / 2, top + 0.45), "3.17 kPa")
        c.text((x + w / 2, -0.5), "little water" if level < 1 else "much water", color="muted")
