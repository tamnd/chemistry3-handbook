"""O3, Chapter 9, fig:cuh-problem-three-shapes. Three valleys with their passes to three products."""

from _o3_09 import levels, page

from chb.figlib import FULL, figure

VALLEYS, PASSES = (0, 4, 8), (72, 68, 70)


@figure("o3-09-problem-three-shapes", size=(FULL, 2.75), kind="energy-profile",
        alt="Three valleys with low hills between them, and over each a pass to its product. Shape 1: valley 0, pass 72. Shape 2: valley "
            "4, pass 68. Shape 3: valley 8, pass 70. All in kilojoules per mole from one zero.")
def views(c):
    page(c, FULL, 2.75)
    levels(c, VALLEYS, PASSES)
