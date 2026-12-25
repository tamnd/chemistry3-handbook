"""A3, Chapter 6, fig:flm-opening. A litre of water, and its six micrograms of iron as a ball beside the head of a pin."""

import math

from _a3 import ANALYTE, page, tint
from _a3_06 import GLASS, STEEL, words

from chb.figlib import FULL, figure

H = 2.6
IRON = 7.874                             # g/cm3, a general value
BALL = 10 * (6 * 6e-6 / IRON / math.pi) ** (1 / 3)      # mm
PIN, CM = 1.5, 2.2                       # the head of a pin in mm (a guess), and centimetres of the drawing for one mm
assert 0.110 < BALL < 0.116


@figure("a3-06-opening-litre-and-grain", size=(FULL, H), kind="drawing",
        alt="A jug with one litre of water. From one point of it two lines lead to a round field that is much enlarged. In it a tiny ball of iron, about a tenth of a millimetre wide, lies beside the head of a pin that is 1.5 millimetres wide. "
            "A line of one millimetre gives the scale.")
def grain(c):
    page(c, FULL, H)
    c.polygon([(0.9, 1.1), (3.9, 1.1), (4.0, 5.0), (0.8, 5.0)], fill=tint(GLASS, 0.3), color=None)
    c.path([(0.65, 5.9), (0.9, 1.1), (3.9, 1.1), (4.15, 5.9)], color=STEEL, width=1.5)
    c.path([(4.1, 5.2), (5.0, 5.1), (4.95, 2.5), (3.97, 2.3)], color=STEEL, width=1.5, smooth=True)
    c.segment((0.7, 5.0), (4.1, 5.0), color=ANALYTE, width=0.9)
    words(c, 2.4, 3.6, "1 litre of", "tap water")
    words(c, 2.4, 0.55, "6 µg of iron are in it", color=ANALYTE)
    x, y, r = 9.6, 3.5, 2.85
    c.segment((2.9, 2.2), (x - 1.0, y + 2.66), color="muted", width=0.7, dash="dashed")
    c.segment((2.9, 2.2), (x - 1.0, y - 2.66), color="muted", width=0.7, dash="dashed")
    c.circle((2.9, 2.2), 0.05, n=12, fill=ANALYTE, color=ANALYTE)
    c.circle((x, y), r, fill="white", color=STEEL, width=1.6)
    c.circle((x - 0.6, y + 0.5), PIN * CM / 2, fill=tint(STEEL, 0.65), color=STEEL, width=1.1)
    c.circle((x + 1.75, y + 0.5), BALL * CM / 2, n=32, fill=ANALYTE, color=ANALYTE, width=0.4)
    words(c, x - 0.6, y + 0.7, "head of", "a pin")
    words(c, x + 1.75, y + 1.35, "iron", color=ANALYTE)
    c.segment((x + 1.75, y + 1.15), (x + 1.75, y + 0.72), color=ANALYTE, width=0.7)
    c.segment((x - CM / 2, y - 1.75), (x + CM / 2, y - 1.75), color="ink", width=1.6)
    words(c, x, y - 2.12, "1 mm")
