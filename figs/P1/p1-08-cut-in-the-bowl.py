"""P1, Chapter 8, fig:pul-cut-in-the-bowl. How the adult holds the toothpick, so that the piece stays in the bowl."""

import math

from _p1_08 import LEFT, PUSH

from chb.figlib import WIDE, figure, tint

COLOURS = "real"
WOOD, BOWL, SKIN, STEEL = "#D9B26F", "#9AA5B1", "#E8B898", "#6B7280"


@figure("p1-08-cut-in-the-bowl", size=(WIDE, 2.9), kind="apparatus",
        alt="A bowl, cut open. A toothpick stands upright inside it with its sharp end up. Two fingers hold it above the mark. The two "
            "blades of the scissors meet at the mark, below the fingers and below the rim. The part under the "
            "mark points to the bottom of the bowl, where a piece from an earlier cut already lies.")
def bowl(c):
    # the wall of the bowl: half an ellipse with a thickness
    a, b = 3.3, 3.5
    outer = [((a + 0.18) * math.cos(t), (b + 0.18) * math.sin(t)) for t in (math.pi + math.pi * i / 60 for i in range(61))]
    inner = [(a * math.cos(t), b * math.sin(t)) for t in (2 * math.pi - math.pi * i / 60 for i in range(61))]
    c.polygon([*outer, *inner], fill=tint(BOWL, 0.45), color="ink", width=0.7)
    # the toothpick, sharp end up
    top, mark, low = 0.75, -1.35, -2.75
    w = 0.09
    c.polygon([(-w, low), (w, low), (w, top - 0.45), (0, top), (-w, top - 0.45)], fill=WOOD, color="ink", width=0.6)
    # fingers: two pads above the mark
    for s in (-1, 1):
        c.circle((s * 0.42, -0.45), 0.33, fill=SKIN, color="ink", width=0.7)
    # blades
    for s in (-1, 1):
        c.polygon([(s * 0.10, mark), (s * 1.75, mark + 0.22), (s * 1.75, mark - 0.12)], fill=tint(STEEL, 0.35), color="ink", width=0.7)
    # a piece of an earlier cut
    c.polygon([(-1.35, -3.02), (-0.45, -3.3), (-0.41, -3.17), (-1.31, -2.89)], fill=WOOD, color="ink", width=0.6)
    c.path([(-0.55, mark), (0.55, mark)], color=PUSH, width=1.2)
    for y0, y, words, colour, x0 in ((top - 0.2, 0.75, "the sharp end: you keep this part", LEFT, 0.12), (-0.45, 0.05, "fingers above the mark", "ink", 0.78),
                                     (mark + 0.1, -0.95, "the cut, below the rim", PUSH, 1.8), (-2.45, -2.45, "this part stays in the bowl", "ink", 0.15)):
        c.path([(x0, y0), (3.7, y)], color="muted", width=0.6)
        c.text((3.7, y), words, pos="right", color=colour, gap=3)
