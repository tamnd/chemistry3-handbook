"""F7, Chapter 14, fig:flx-seven. Iodine heptafluoride with numbers on its atoms. The seven bonds are drawn with one length."""

import math

from _f7_14 import BLUE, ORANGE, model, page

from chb.figlib import FULL, figure


@figure("f7-14-problem-seven-fluorines", size=(FULL, 2.7), kind="molecule-3d",
        alt="A model of iodine heptafluoride. The atoms 1 and 2 stand above and below the iodine atom on the axis, and the atoms 3 to 7 stand round it in a belt of five.")
def seven(c):
    page(c, FULL, 2.7)
    belt = [(1.85 * math.cos(math.radians(72 * k)), 1.85 * math.sin(math.radians(72 * k)), 0) for k in range(5)]
    model(c, (24, 22, 1.25, (6.73, 3.43)), [(0, 0, 0), (0, 0, 1.85), (0, 0, -1.85), *belt], [(0, k) for k in range(1, 8)], ("", 1, 2, 3, 4, 5, 6, 7), ("", ORANGE, ORANGE, *(BLUE,) * 5), 0.31, "I")
