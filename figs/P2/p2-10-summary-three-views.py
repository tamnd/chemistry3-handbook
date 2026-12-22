"""P2, Chapter 10, fig:sto-summary. The chapter in three views: carbon dioxide goes in and the stone goes; it leaves and stone comes."""

import math

from _p2_10 import BACK, CLEAR, STONE, STONE_LINE, block, box, carbonate, dioxide, disc, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

WATER = "#7FA9C9"
IN = ch.equation({"CaCO3": 1, "CO2": 1, "H2O": 1}, {"Ca^2+": 1, "HCO3-": 2},
                 {"CaCO3": "s", "CO2": "g", "H2O": "l", "Ca^2+": "aq", "HCO3-": "aq"})
LEFT, RIGHT = IN.split("\\longrightarrow")


def drop(c, x, y, s=1.0):
    arc = [(x + 0.22 * s * math.cos(math.radians(a)), y + 0.22 * s * math.sin(math.radians(a))) for a in range(-200, 21, 10)]
    c.path([(x, y + 0.6 * s), *arc], closed=True, color=None, fill=WATER)


@figure("p2-10-summary-three-views", size=(FULL, 3.4), kind="three-views",
        alt="Two rows of three pictures. Above, the stone goes: water in a crack under brown soil; the edge of a crystal, a "
            "molecule of carbon dioxide that comes in, one calcium and two hydrogencarbonate ions in the water; the equation "
            "to the right. Below, the stone comes: a stalactite with a drop; the same ions, carbon dioxide that goes out, "
            "and a crystal with one more pair; the equation to the left.")
def summary(c):
    for x, words in ((2.9, "what you see"), (12.4, "what the particles do"), (22.6, "what the symbols say")):
        c.text((x, 16.6), words)
    # above: soil, rock and a crack
    c.path([(0.2, 9.2), (5.6, 9.2), (5.6, 13.7), (0.2, 13.7)], closed=True, color=None, fill=tint(STONE, 0.15), layer=BACK)
    c.path([(0.2, 13.7), (5.6, 13.7), (5.6, 15.0), (0.2, 15.0)], closed=True, color=None, fill="#8A6A4A", layer=BACK)
    c.path([(2.7, 13.7), (2.3, 12.6), (2.6, 11.5), (2.2, 10.4), (2.4, 9.2), (3.4, 9.2), (3.3, 10.5), (3.5, 11.6), (3.2, 12.6), (3.1, 13.7)],
           closed=True, color=STONE_LINE, width=0.7, fill=CLEAR)
    c.text((2.9, 14.35), "soil", color="white")
    c.text((2.9, 8.5), "the crack gets wider")
    # below: a stalactite with a drop
    c.path([(0.2, 6.2), (5.6, 6.2), (5.6, 7.4), (0.2, 7.4)], closed=True, color=None, fill=tint(STONE, 0.15), layer=BACK)
    left = [(2.9 - 0.75 * (1 - t / 10) ** 0.55, 6.2 - 3.4 * t / 10) for t in range(11)]
    c.path(left + [(5.8 - a, b) for a, b in reversed(left[:-1])], closed=True, color=STONE_LINE, width=0.8, fill=STONE)
    drop(c, 2.9, 2.55, 1.2)
    drop(c, 2.9, 1.3, 1.2)
    c.text((2.9, 0.2), "the stalactite grows")
    for y, out in ((8.9, False), (0.6, True)):
        box(c, 7.0, y, 17.8, y + 6.4)
        block(c, 7.9, y + 0.75, 8, 2, step=1.24, skip=() if out else ((6, 1), (7, 1)))
        carbonate(c, (9.2, y + 4.1), (70,))
        carbonate(c, (12.0, y + 4.9), (200,))
        disc(c, (10.7, y + 3.4), "Ca^2+")
        dioxide(c, (15.2, y + 4.9))
        a, b = (15.2, y + 6.3), (15.2, y + 5.4)
        c.arrow(*((b, (15.2, y + 6.75)) if out else ((15.2, y + 6.75), b)), color="#B3372B", width=1.6)
        del a
        c.label((22.6, y + 4.6), LEFT, pos="center")
        c.arrow(*(((22.6, y + 2.5), (22.6, y + 3.8)) if out else ((22.6, y + 3.8), (22.6, y + 2.5))), width=1.4)
        c.label((22.6, y + 1.7), RIGHT, pos="center")
    c.text((12.4, -0.2), "not to scale; the water is not drawn", color="muted")
    c.view(0, 27.2, -0.6, 17.0)
