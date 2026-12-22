"""F2, Chapter 4, fig:wei-problem-which-tool. Problem: a shelf of tools in one scale, in centimetres. One of them is a trap."""

import math

from _f2_04 import STEEL, WATER
from _f2_04_pipette import pipette

from chb.figlib import FULL, figure
from chb.figlib import glass as ch


def tall(c, x, d, high, capacity, marks, every):
    """A measuring cylinder, d wide inside, with its capacity at `high` cm."""
    c.path([(x - 1.35 * d / 2 - 0.2, high * 1.14 + 0.5), (x - d / 2, high * 1.14), (x - d / 2, 0.6), (x + d / 2, 0.6), (x + d / 2, high * 1.14 + 0.4)], width=1.0)
    c.segment((x - 1.3 * d - 0.6, 0.3), (x + 1.3 * d + 0.6, 0.3), width=2.4)
    for i in range(1, marks + 1):
        z = 0.6 + high * i / marks
        c.segment((x - d / 2, z), (x + (0.08 if i % every == 0 else -0.18) * d, z), width=0.5)
    assert abs(math.pi * d * d / 4 * high - capacity) < 0.02 * capacity, math.pi * d * d / 4 * high


@figure("f2-04-problem-which-tool", size=(FULL, 2.5), kind="apparatus",
        alt="A shelf in one scale: a beaker with a few printed lines up to 200 millilitres, a volumetric flask of 250 millilitres with a ring on its neck, a small measuring "
            "cylinder of 10 millilitres and a taller one of 25 millilitres. In front of them lies a pipette of 25 millilitres with one ring.")
def which_tool(c):
    c.view(-6, 54, -6.5, 20.5)
    c.segment((-6, 0), (54, 0), color=STEEL, width=1.4)
    b = ch.beaker(c, (1, 0.1), 250, 0, WATER)
    shape = [(0, 0), (0.9, 0), (1, 0.1), (1, 2.7)]
    k = (250 / ch.volume(shape, 0.8 * 2.7)) ** (1 / 3)
    for v in (50, 100, 150, 200):
        z = ch.level([(k * r, k * h) for r, h in shape], v) + 0.1
        c.segment((1 - 0.92 * k, z), (1 - 0.45 * k, z), width=0.8)
        if v in (100, 200):
            c.text((1 - 0.4 * k, z), str(v), pos="right", gap=1)
    ch.volumetric_flask(c, (17, 0.1), 250, 0, WATER)
    tall(c, 31, 1.25, 8.15, 10, 10, 5)
    tall(c, 42, 1.5, 14.15, 25, 25, 5)
    pipette(c, (3, -4.0), mark=27.5, shape=[(0.09, 0), (0.3, 1.6), (0.3, 12), (0.95, 13.2), (0.95, 20.4), (0.27, 21.6), (0.27, 40)], lean=90)
    for x, words in ((1, "250 mL"), (17, "250 mL"), (31, "10 mL"), (42, "25 mL")):
        c.text((x, -0.5), words, pos="below", gap=1)
    c.text((44, -4.0), "25 mL", pos="right", gap=2)
    assert b
