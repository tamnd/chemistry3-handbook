"""P2, Chapter 11, fig:ele-real-battery. An alkaline battery in section. The parts are those of energizer2018, page 3; the
drawing is our own and the thicknesses are not to scale."""

import math
import random

from _p2_11 import ZINC, electron, plate

from chb.figlib import BACK, FULL, MARK, figure, tint

STEEL = "#4A5560"
MNO2 = "#5C4A42"
BRASS = "#C9A227"
PAPER = "#F4EFE3"


@figure("p2-11-real-battery", size=(FULL, 3.4), kind="apparatus",
        alt="Section of a cylindrical battery, plus end up. From the outside in: a steel can, a thick dark ring of manganese "
            "dioxide with carbon, a thin separator, a grey gel with grains of zinc, and a brass nail in the middle that "
            "stands on the lower cover. A plastic seal at the lower end keeps the can and the lower cover apart. A wire "
            "with a lamp runs from the lower cover to the upper one, and electrons move up through it.")
def real_battery(c):
    x0, x1, y0, y1 = 3.6, 6.6, 0.55, 5.0
    m = (x0 + x1) / 2
    plate(c, x0, y0, x1, y1, STEEL, 0.25, width=0.9)                               # the can
    plate(c, m - 0.45, y1, m + 0.45, y1 + 0.22, STEEL, 0.25, width=0.9)            # the plus end
    plate(c, x0 + 0.13, y0 + 0.5, x1 - 0.13, y1 - 0.15, MNO2, width=0.4)
    plate(c, x0 + 0.7, y0 + 0.5, x1 - 0.7, y1 - 0.5, PAPER, width=0.4)
    plate(c, x0 + 0.82, y0 + 0.5, x1 - 0.82, y1 - 0.62, ZINC, 0.65, width=0.4)
    rng, grains = random.Random(11), []                                            # grains of zinc, each with room
    while len(grains) < 60:
        g = rng.uniform(x0 + 0.92, x1 - 0.92), rng.uniform(y0 + 0.62, y1 - 0.72)
        if abs(g[0] - m) > 0.17 and all(math.dist(g, h) > 0.15 for h in grains):
            grains.append(g)
            c.circle(g, 0.05, color=None, fill=ZINC, layer=MARK)
    plate(c, x0, y0 - 0.02, x1, y0 + 0.5, "#FFFFFF", width=0.4)                      # the seal
    plate(c, m - 0.09, y0 - 0.1, m + 0.09, y1 - 1.35, BRASS, width=0.6)              # the nail
    plate(c, x0 + 0.3, y0 - 0.25, x1 - 0.3, y0 - 0.08, STEEL, 0.25, width=0.9)     # the minus end
    # the wire with a lamp on the left
    wx = 1.3
    c.path([(m, y0 - 0.25), (m, y0 - 0.55), (wx, y0 - 0.55), (wx, 2.35)], width=1.0)
    c.path([(wx, 3.15), (wx, y1 + 0.5), (m, y1 + 0.5), (m, y1 + 0.24)], width=1.0, arrow="->")
    c.circle((wx, 2.75), 0.4, width=1.0, fill=tint("#F2C230", 0.5), layer=BACK)
    for s in (1, -1):
        c.segment((wx - 0.28, 2.75 - 0.28 * s), (wx + 0.28, 2.75 + 0.28 * s), width=0.8)
    for y in (0.9, 1.6, 4.0, 4.7):
        electron(c, (wx, y), 0.14)
    c.text((x0 - 0.3, y1 + 0.1), "+", pos="left", gap=0)
    c.text((x0 - 0.3, y0 - 0.12), "−", pos="left", gap=0)
    # the parts and what each does
    rows = ((4.95, x1 - 0.04, "steel can: brings the electrons in"),
            (4.1, x1 - 0.42, "manganese dioxide with carbon: takes them"),
            (3.25, x1 - 0.76, "separator, wet with KOH solution: the bridge"),
            (2.4, x1 - 1.05, "zinc grains in a wet gel: gives them"),
            (1.55, m + 0.05, "brass nail: leads them out"),
            (0.7, x1 - 0.3, "plastic seal: keeps plus and minus apart"))
    for y, x, words in rows:
        c.segment((x, y), (7.1, y), color="ink", width=0.6, layer=MARK)
        c.circle((x, y), 0.045, color="ink", width=0.4, fill="ink", layer=MARK)
        c.text((7.2, y), words, pos="right", gap=0)
