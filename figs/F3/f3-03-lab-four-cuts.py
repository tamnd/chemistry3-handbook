"""F3, Chapter 3, fig:sca-lab-four-cuts. The list of 2000 coins as a strip, and the cuts of steps 3, 4, 5 and 7."""

import random

from _f3_03 import MEAN, READ

from chb.figlib import FULL, figure, tint

PACKAGES, SIZE = 8, 250
SHADE = [tint(READ, 0.12 + 0.11 * k) for k in range(PACKAGES)]
MIXED = [k for k in range(PACKAGES) for _ in range(SIZE)]
random.Random(3).shuffle(MIXED)                     # a drawing of the idea: any order would do
assert len(MIXED) == 2000 and SIZE // 25 == 10 and SIZE // 125 == 2


@figure("f3-03-lab-four-cuts", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="The list of 2000 coins drawn four times as a long strip, with the eight packages in eight shades. Step 3 cuts "
            "it between the packages, into 8 pieces of 250. Step 4 cuts each package into 10 parts of 25. Step 5 cuts "
            "each package into two halves of 125. In step 7 the shades are mixed all over the strip, and it is cut again "
            "into 8 pieces of 250.")
def lab_four_cuts(c):
    x0, w, h = 92, 280, 17
    rows = [("step 3", "8 of 250", 1), ("step 4", "80 of 25", 10), ("step 5", "16 of 125", 2), ("step 7", "8 of 250", 0)]
    for r, (step, words, parts) in enumerate(rows):
        y = 134 - 37 * r
        c.text((4, y + 13), step, pos="right", gap=0, color=MEAN)
        c.text((4, y + 3), words, pos="right", gap=0)
        if parts:
            for k in range(PACKAGES):
                a = x0 + k * w / 8
                c.polygon([(a, y), (a + w / 8, y), (a + w / 8, y + h), (a, y + h)], fill=SHADE[k], width=0, color=SHADE[k])
            for k in range(PACKAGES * parts + 1):
                whole = k % parts == 0
                a = x0 + k * w / (8 * parts)
                c.segment((a, y - (3 if whole else 0)), (a, y + h + (3 if whole else 0)), color=MEAN,
                          width=1.2 if whole else 0.6)
        else:
            n = 280
            for k in range(n):
                a = x0 + k * w / n
                s = SHADE[MIXED[k * 2000 // n]]
                c.polygon([(a, y), (a + w / n, y), (a + w / n, y + h), (a, y + h)], fill=s, width=0.1, color=s)
            for k in range(PACKAGES + 1):
                a = x0 + k * w / 8
                c.segment((a, y - 3), (a, y + h + 3), color=MEAN, width=1.2)
        if r == 0:
            for k in range(PACKAGES):
                c.text((x0 + (k + 0.5) * w / 8, y + h + 9), str(k + 1), gap=0)
            c.text((4, y + h + 9), "package", pos="right", gap=0)
    c.text((x0 + w / 2, 5), "first coin of the list on the left, last coin on the right", gap=0)
