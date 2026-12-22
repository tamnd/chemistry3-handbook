"""F3, Chapter 3, fig:sca-lab-three-views. The scatter of the fills: the display, the drop at the tip, the symbols."""

import math

from _f3_03 import MEAN, READ, SPREAD, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

HAND, SCALE = 0.10, 0.03                               # in g; the scale of the lab with steps of 0.1 g
BOTH = math.hypot(HAND, SCALE)
assert round(BOTH, 3) == 0.104
DROP = 0.05 / 18.015 * 6.022e23                        # the molecules in 0.05 g of water
assert 1.6e21 < DROP < 1.7e21


@figure("f3-03-lab-three-views", size=(FULL, 2.2), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you see: three displays with 9.98, 10.07 and 9.91 grams. What the particles do: a drop hangs "
            "at the tip of the syringe, and a line says that 0.05 grams are 1.7 times ten to the 21 molecules. What the symbols say: a "
            "triangle with a right angle, a long side of 0.10 grams for the hand and a short side of 0.03 grams for the scale. "
            "Its longest side, the display, is 0.104 grams.")
def lab_three_views(cs):
    see, drop, says = ch.three_views(*cs)
    for k, m in enumerate(("9.98 g", "10.07 g", "9.91 g")):
        y = 6.5 - 2.4 * k
        see.rounded_rect(3.6, y, 8.6, y + 1.5, 0.15, width=0.8, fill="white")
        see.text((6.1, y + 0.75), m, pos="center")
        see.text((3.2, y + 0.75), f"{k + 1}", pos="left", gap=0, color="muted")
    drop.path([(4.0, 8.9), (4.0, 7.2), (4.55, 6.7), (4.55, 5.2), (5.45, 5.2), (5.45, 6.7), (6.0, 7.2), (6.0, 8.9)], width=1.0)
    drop.circle((5.0, 4.35), 0.95, fill=tint(READ, 0.6), color=READ, width=0.8)
    drop.polygon([(4.57, 5.2), (5.43, 5.2), (5.43, 6.7), (5.9, 7.2), (4.1, 7.2), (4.57, 6.7)], fill=tint(READ, 0.6), color=None)
    drop.text((5.0, 2.5), "0.05 g of water", pos="center")
    drop.label((5.0, 1.3), r"1.7\times10^{21}\ \text{molecules}", pos="center", color=READ)
    u = 7.6 / HAND
    x, y = 1.2, 4.2
    says.segment((x, y), (x + HAND * u, y), color=READ, width=1.8)
    says.segment((x + HAND * u, y), (x + HAND * u, y + SCALE * u), color=SPREAD, width=1.8)
    says.segment((x, y), (x + HAND * u, y + SCALE * u), color=MEAN, width=1.8)
    says.path([(x + HAND * u - 0.35, y), (x + HAND * u - 0.35, y + 0.35), (x + HAND * u, y + 0.35)], color="ink", width=0.6)
    says.text((5.0, y - 0.7), "hand, 0.10 g", pos="center", color=READ)
    says.text((x + HAND * u, y + SCALE * u + 0.95), "scale, 0.03 g", pos="left", gap=0, color=SPREAD)
    says.text((1.0, y + 2.0), "both, 0.104 g", pos="right", gap=0, color=MEAN)
    says.label((5.0, 1.6), r"s^2 = s_\mathrm{h}^2 + s_\mathrm{b}^2", pos="center")
