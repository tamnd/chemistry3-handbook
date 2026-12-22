"""F3, Chapter 6, fig:prp-step-between-rods. Two long rods with a long ruler, or the step between their ends. Invented numbers."""

from math import sqrt

from _f3_06 import MEAN, READ, SPREAD, block

from chb.figlib import FULL, figure

assert f"{sqrt(2) * 0.5:.1f}" == "0.7"


@figure("f3-06-step-between-rods", size=(FULL * 0.85, 2.5), panels=2, cols=2, kind="apparatus",
        alt="On the left two tall rods side by side with a tall ruler, and a reading at the top of each: the difference is 2.0 plus or minus 0.7 "
            "millimetres. On the right only the tops of the two rods, much larger, and a small gauge for the step between them: 2.00 plus or minus 0.02 "
            "millimetres.")
def step_between_rods(cs):
    c, z = cs
    block(c, 0, 0, 0.9, 5.6, "muted", light=0.85)
    for j in range(29):
        c.segment((0.9, 0.2 * j), (0.9 - (0.42 if j % 5 == 0 else 0.22), 0.2 * j), width=0.5)
    block(c, 1.6, 0, 0.7, 5.2, READ)
    block(c, 2.9, 0, 0.7, 5.0, MEAN)
    for x, y in ((1.6, 5.2), (2.9, 5.0)):
        c.segment((0.9, y), (x, y), color=SPREAD, width=0.9, dash="dashed")
    c.segment((-0.3, 0), (4.2, 0), width=1.2)
    c.text((4.0, 4.0), "read two times", pos="right", gap=0)
    c.text((4.0, 3.2), "2.0 ± 0.7 mm", pos="right", gap=0, color=SPREAD)
    c.caption = "subtract two lengths"
    block(z, 0, 0, 2.0, 4.3, READ)
    block(z, 2.0, 0, 2.0, 2.9, MEAN)
    z.path([(3.0, 2.9), (3.0, 4.9), (0.6, 4.9), (0.6, 4.3)], width=2.2)
    z.path([(2.7, 2.9), (3.3, 2.9)], width=2.2)
    z.path([(0.3, 4.3), (0.9, 4.3)], width=2.2)
    z.segment((4.0, 4.3), (2.0, 4.3), color=SPREAD, width=0.9, dash="dashed")
    z.arrow((3.6, 2.95), (3.6, 4.25), color=SPREAD, width=1.1)
    z.arrow((3.6, 4.25), (3.6, 2.95), color=SPREAD, width=1.1)
    z.segment((-0.3, 0), (4.6, 0), color="white", width=0.1)
    z.text((4.4, 4.0), "read once", pos="right", gap=0)
    z.text((4.4, 3.2), "2.00 ± 0.02 mm", pos="right", gap=0, color=SPREAD)
    z.caption = "measure the step"
