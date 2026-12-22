"""F2, Chapter 4, fig:wei-five-tools. 25 mL of water in five tools, all in one scale."""

import math

from _f2_04 import STEEL, WATER, tint
from _f2_04_pipette import cut

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

V = 25.0


def high(d):
    """The height of 25 mL in a tube with the inner width d, in cm."""
    return V / (math.pi * d * d / 4)


JUG, CYL, BUR = high(10.0), high(1.5), high(1.15)
assert abs(JUG - 0.318) < 0.001 and abs(CYL - 14.1) < 0.1 and abs(BUR - 24.1) < 0.1


@figure("f2-04-five-tools", size=(FULL, 3.3), kind="apparatus",
        alt="Five tools in one scale, each with 25 millilitres of water. In the jug the water is a layer 3 millimetres high. In the cylinder it is a "
            "column of 14 centimetres. In the flask it ends in a narrow neck, in the pipette in a narrow tube. In the burette it is a stretch of 24 centimetres.")
def five_tools(c):
    c.view(-8, 62, -3.2, 40)
    c.segment((-7, 0), (61, 0), color=STEEL, width=1.0)
    # the jug
    c.path([(5, 11), (8.2, 10.5), (8, 4), (5, 3)], width=1.6, color=STEEL)
    c.polygon([(-5, 0), (5, 0), (5, JUG), (-5, JUG)], fill=WATER, color=None)
    c.path([(-6.2, 13), (-5, 12), (-5, 0), (5, 0), (5, 13)], width=1.1)
    for i in range(1, 5):
        c.segment((-2, 2.55 * i), (1, 2.55 * i), width=0.7)
    # the cylinder
    x = 16.5
    c.polygon([(x - 0.75, 0.5), (x + 0.75, 0.5), (x + 0.75, 0.5 + CYL), (x - 0.75, 0.5 + CYL)], fill=tint(WATER, 0.45), color=None)
    c.path([(x - 1.2, 18.4), (x - 0.75, 17.8), (x - 0.75, 0.5), (x + 0.75, 0.5), (x + 0.75, 18.4)], width=1.0)
    c.segment((x - 2.1, 0.25), (x + 2.1, 0.25), width=2.2)
    for i in range(1, 26):
        c.segment((x - 0.75, 0.5 + CYL * i / 25), (x - (0.0 if i % 5 == 0 else 0.35), 0.5 + CYL * i / 25), width=0.5)
    # the flask
    ch.glass.volumetric_flask(c, (28, 0.1), 25, 25, WATER)
    # the pipette, in the hand of nobody: a body of 21 mL and two tubes
    x, shape = 40, [(0.08, 0), (0.28, 1.4), (0.28, 11), (0.9, 12.2), (0.9, 19.4), (0.24, 20.6), (0.24, 37)]
    vol = sum(math.pi * (z1 - z0) * (r0 * r0 + r0 * r1 + r1 * r1) / 3 for (r0, z0), (r1, z1) in zip(shape, shape[1:], strict=False) if z1 <= 20.6)
    mark = 20.6 + (V - vol) / (math.pi * 0.24 ** 2)
    assert 21 < mark < 34, (vol, mark)
    part = cut(shape, 0, mark)
    c.path([(x - r, z + 1) for r, z in part] + [(x + r, z + 1) for r, z in reversed(part)], closed=True, fill=tint(WATER, 0.45), color=None)
    for s in (-1, 1):
        c.path([(x + s * r, z + 1) for r, z in shape], width=0.9)
    c.segment((x - 0.8, mark + 1), (x + 0.8, mark + 1), width=1.4)
    # the burette, cut below the 26 mL mark
    x, top, cutat = 53, 38.0, 38.0 - high(1.15) - 1.4
    y = top - 1.5
    c.polygon([(x - 0.575, y - BUR), (x + 0.575, y - BUR), (x + 0.575, y), (x - 0.575, y)], fill=tint(WATER, 0.45), color=None)
    c.polygon([(x - 0.575, 5.6), (x + 0.575, 5.6), (x + 0.575, y - BUR), (x - 0.575, y - BUR)], fill=tint(WATER, 0.88), color=None)
    for s in (-1, 1):
        c.segment((x + s * 0.575, top + 1), (x + s * 0.575, cutat), width=0.9)
        c.path([(x + s * 0.575, 10.6), (x + s * 0.575, 5.6), (x + s * 0.12, 4.2), (x + s * 0.12, 1.2)], width=0.9)
        c.path([(x + s * 0.575 - 0.6, cutat - 0.4 if s < 0 else cutat + 0.2), (x + s * 0.575 + 0.6, cutat + 0.2 if s < 0 else cutat - 0.4)], width=0.8)
    c.rounded_rect(x - 1.6, 4.3, x + 1.6, 5.2, 0.3, fill=tint(STEEL, 0.3), width=0.8)
    for i in range(0, 26):
        c.segment((x - 0.575, y - BUR * i / 25), (x - (0.0 if i % 5 == 0 else 0.3), y - BUR * i / 25), width=0.5)
    c.text((x + 0.6, y), "0", pos="right", gap=3)
    c.text((x + 0.6, y - BUR), "25", pos="right", gap=3)
    for x, words in ((0, "jug"), (16.5, "cylinder"), (28, "flask"), (40, "pipette"), (53, "burette")):
        c.text((x, -1.9), words, gap=0)
