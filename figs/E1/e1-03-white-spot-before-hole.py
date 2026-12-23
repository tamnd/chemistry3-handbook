"""E1, Chapter 3, fig:tee-spot. A cut through a white spot, with the closed layer and the zone of pores."""

import random

from _e1 import page, tint
from _e1_03 import DENTINE, ENAMEL, STRUT, block

from chb.figlib import FULL, figure

UM = 1 / 80                                                 # cm of drawing for one micrometre


@figure("e1-03-white-spot-before-hole", size=(FULL, 2.35), kind="drawing",
        alt="A cut through enamel. At the top is a closed layer 70 micrometres thick. Under it lies a zone, 100 to 200 micrometres thick, full of small pores. Under that is "
            "sound enamel.")
def spot(c):
    page(c, FULL, 2.35)
    x0, x1, top = 0.3, 8.6, 5.0
    block(c, x0, 0.3, x1, top, "", ENAMEL, 0.68)
    skin = top - 70 * UM
    m, dice, put = (x0 + x1) / 2, random.Random(8), []
    deep = lambda x: (100 + 100 * max(0, 1 - ((x - m) / 3.4) ** 2)) * UM
    edge = [(m - 3.5 + 0.1 * k, skin - deep(m - 3.5 + 0.1 * k)) for k in range(71)]
    c.path([(m - 3.5, skin), *edge, (m + 3.5, skin)], closed=True, color=None, fill=tint(ENAMEL, 0.9))
    while len(put) < 150:
        x, y = dice.uniform(m - 3.4, m + 3.4), dice.uniform(skin - 2.5, skin - 0.12)
        if y > skin - deep(x) + 0.1 and all((x - q[0]) ** 2 + (y - q[1]) ** 2 > 0.05 for q in put):
            put.append((x, y))
            c.circle((x, y), 0.07, color=ENAMEL, fill="white", width=0.6)
    c.text((m, 0.95), STRUT + "sound enamel")
    for y0, y1, a, b in ((top, skin, "closed layer", "about 70 µm"), (skin, skin - 200 * UM, "zone with many pores", "100 to 200 µm")):
        c.path([(x1 + 0.15, y0 - 0.04), (x1 + 0.35, y0 - 0.04), (x1 + 0.35, y1 + 0.04), (x1 + 0.15, y1 + 0.04)], color="muted", width=0.8)
        c.text((x1 + 0.55, (y0 + y1) / 2 + 0.2), STRUT + a, pos="right", gap=0)
        c.text((x1 + 0.55, (y0 + y1) / 2 - 0.22), STRUT + b, pos="right", gap=0, color="mutedtext")
    c.text((m, 5.45), STRUT + "outside: film and saliva", color="mutedtext")
    c.segment((x1 + 0.55, 0.75), (x1 + 0.55 + 100 * UM, 0.75), color="ink", width=2.0)
    c.text((x1 + 0.7 + 100 * UM, 0.75), STRUT + "100 µm", pos="right", gap=0)
