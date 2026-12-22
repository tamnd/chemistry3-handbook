"""F2, Chapter 3, fig:eha-lab-gloves-setup. The table of the home lab, seen from above."""

import math

from _f2_03 import GLOVE, LIQUID, STEEL, open_hand

from chb.figlib import FULL, figure, tint


def oval(x, y, a, b, n=48):
    return [(x + a * math.cos(2 * math.pi * k / n), y + b * math.sin(2 * math.pi * k / n)) for k in range(n)]


@figure("f2-03-lab-gloves-setup", size=(FULL, 3.0), kind="drawing",
        alt="A table from above, covered with newspaper. In the middle stands a wide bowl, and two gloved hands are over it. On the left lie five pairs of folded gloves and two "
            "pairs of safety glasses. On the right stand a cup with red water, marked not for drinking, with a spoon beside it, and ten sheets of white paper with a pen. "
            "Under the table edge on the right there is a bin with a lid.")
def table(c):
    c.view(0, 13.4, 0, 7.58)
    c.rounded_rect(0.15, 0.35, 11.6, 7.3, 0.15, fill=tint(STEEL, 0.93), width=0.9)
    for x, y in ((0.5, 0.7), (4.2, 0.65), (7.9, 0.7), (0.5, 4.1), (4.2, 4.15), (7.9, 4.1)):       # newspapers
        for k in range(5):
            c.segment((x, y + 0.55 * k + 0.2), (x + 3.2, y + 0.55 * k + 0.2), color="light", width=0.5)
    # gloves
    for k in range(5):
        x, y = 0.75, 6.0 - 0.72 * k
        for d in (0.0, 0.18):
            c.rounded_rect(x + d, y - d * 0.5, x + 1.5 + d, y + 0.42 - d * 0.5, 0.1, fill=tint(GLOVE, 0.45), color=GLOVE, width=0.8)
    c.text((0.75, 6.95), "five pairs of gloves", pos="right", gap=0)
    # two pairs of glasses
    for y in (1.75, 0.95):
        for x in (0.95, 1.65):
            c.rounded_rect(x, y, x + 0.58, y + 0.36, 0.1, fill=tint("#3B78A8", 0.8), width=1.1)
        c.segment((1.53, y + 0.22), (1.65, y + 0.22), width=1.2)
        c.segment((0.95, y + 0.3), (0.72, y + 0.2), width=1.2)
        c.segment((2.23, y + 0.3), (2.46, y + 0.2), width=1.2)
    c.text((0.75, 2.45), "glasses for two", pos="right", gap=0)
    # the bowl and the hands
    c.polygon(oval(5.55, 4.1, 2.05, 1.75), fill="white", width=1.2)
    c.polygon(oval(5.55, 4.1, 1.7, 1.42), fill=tint(LIQUID, 0.86), width=0.7)
    open_hand(c, (4.75, 2.55), 1.3, angle=-6, arm=1.55)
    open_hand(c, (6.35, 2.55), 1.3, angle=6, flip=True, arm=1.55)
    c.text((5.55, 6.15), "bowl", pos="above", gap=0)
    # the cup and the spoon
    c.polygon(oval(9.0, 5.5, 0.62, 0.62), fill="white", width=1.1)
    c.polygon(oval(9.0, 5.5, 0.5, 0.5), fill=tint(LIQUID, 0.35), width=0.7)
    c.text((8.35, 6.6), "not for drinking", pos="right", gap=0, color=LIQUID)
    c.segment((10.25, 4.9), (10.65, 6.0), color=STEEL, width=2.2)
    c.polygon(oval(10.17, 4.72, 0.17, 0.25), fill=tint(STEEL, 0.6), color=STEEL, width=0.9)
    # paper and a pen
    for k in range(3):
        c.polygon([(8.45 + 0.12 * k, 1.2 - 0.1 * k), (10.2 + 0.12 * k, 1.2 - 0.1 * k), (10.2 + 0.12 * k, 3.6 - 0.1 * k), (8.45 + 0.12 * k, 3.6 - 0.1 * k)], fill="white", width=0.7)
    c.segment((10.85, 1.3), (10.95, 3.0), width=2.0)
    c.text((8.45, 3.95), "ten sheets", pos="right", gap=0)
    # the bin beside the table
    c.polygon([(12.0, 0.45), (13.1, 0.45), (13.25, 2.1), (11.85, 2.1)], fill=tint(STEEL, 0.7), width=1.0)
    c.rounded_rect(11.78, 2.1, 13.32, 2.35, 0.08, fill=tint(STEEL, 0.45), width=0.9)
    c.text((12.55, 2.45), "bin", pos="above", gap=1)
