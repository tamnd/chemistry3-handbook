"""P2, Chapter 4, fig:why-ways-in-ice. The data lab: the entropy that is missing, beside R ln w for four counts."""

import math

from _p2_04 import GAP, WATER, R

from chb.figlib import BACK, FULL, figure, tint

COUNTS = (("1", 1.0), ("3/2", 1.5), ("2", 2.0), ("3", 3.0), ("4", 4.0))


@figure("p2-04-ways-in-ice", size=(FULL, 1.5), aspect="equal", kind="graph",
        alt="A number line of entropy from 0 to 12 joules per mole and kelvin. Marks show R times the logarithm of w: 0 for one "
            "way, 3.37 for three halves, 5.76 for two, 9.13 for three and 11.53 for four. A narrow band from 3.17 to 3.57 "
            "holds only the mark for three halves.")
def ways_in_ice(c):
    c.polygon([(GAP - 0.2, -0.45), (GAP + 0.2, -0.45), (GAP + 0.2, 1.05), (GAP - 0.2, 1.05)], fill=tint(WATER, 0.65), color=None,
              layer=BACK)
    c.arrow((0, 0), (12.6, 0), width=0.8)
    for t in range(0, 13, 2):
        c.segment((t, -0.08), (t, 0.08), width=0.7)
        c.text((t, -0.1), str(t), pos="below", size="small")
    c.text((12.7, 0), "J/(mol K)", pos="right", size="small")
    for name, w in COUNTS:
        x = R * math.log(w)
        inside = abs(x - GAP) < 0.2
        assert inside == (name == "3/2")
        c.point((x, 0), size=4, color="accent" if inside else "ink")
        c.label((x, 0.2), f"w = {name}", pos="above", color="accent" if inside else "ink")
    c.text((GAP, 1.1), "your gap, 3.37 ± 0.2", pos="above", color=WATER)
