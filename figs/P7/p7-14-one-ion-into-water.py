"""P7, Chapter 14, fig:abs-one-ion-into-water. A proton outside, and a proton with its water."""

import math

from _p7 import CATION, WATER, ion, page
from _p7_04 import water
from _p7_14 import SKIN, say, tint

from chb.figlib import BACK, FULL, MARK, figure

assert round(SKIN) == -1088
OTHERS = ((4.9, 1.0, 20), (6.6, 3.95, 200), (6.2, 0.75, 95), (12.3, 4.0, 250), (12.7, 0.9, 130), (5.1, 2.45, 300), (12.5, 2.5, 100), (11.3, 0.7, 60))


@figure("p7-14-one-ion-into-water", size=(FULL, 2.6), kind="particles",
        alt="Left, in empty space: one proton. An arrow leads into water. There the proton sits on one molecule, so that this molecule has three hydrogens and a plus charge, and each of the three holds one more molecule by its oxygen.")
def into(c):
    page(c, FULL, 2.6)
    c.path([(4.3, 0.2), (13.2, 0.2), (13.2, 4.6), (4.3, 4.6)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    c.segment((4.3, 4.6), (13.2, 4.6), width=0.7, color=WATER)
    ion(c, 1.7, 5.3, 1, r=0.2)
    say(c, (1.95, 5.75), "a proton, by itself")
    c.arrow((2.1, 5.15), (5.6, 3.55), width=1.4, color="accent")
    say(c, (3.1, 4.3), "−1088 kJ", pos="left", gap=0, color="accent")
    x, y, s = 9.0, 2.3, 0.75
    for a in (90, 210, 330):
        t = math.radians(a)
        c.circle((x + 0.62 * s * math.cos(t), y + 0.62 * s * math.sin(t)), 0.3 * s, color=CATION, width=1.0, fill="white", layer=MARK)
        far = 1.75
        c.segment((x + 0.95 * s * math.cos(t), y + 0.95 * s * math.sin(t)), (x + 1.27 * math.cos(t), y + 1.27 * math.sin(t)), width=1.2, dash="dotted")
        water(c, x + (far - 0.1) * math.cos(t), y + (far - 0.1) * math.sin(t), a, s=0.68)
    c.circle((x, y), 0.5 * s, color="ink", width=0.5, fill="#C8372D", layer=MARK)
    c.segment((x - 0.14, y), (x + 0.14, y), color="white", width=1.2, layer=MARK)
    c.segment((x, y - 0.14), (x, y + 0.14), color="white", width=1.2, layer=MARK)
    for p in OTHERS:
        water(c, *p, s=0.5)
