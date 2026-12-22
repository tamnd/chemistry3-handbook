"""F3, Chapter 13, fig:con-problem-coil-twice. The two halves of the work with a Kibble balance: hold the weight, and move the coil."""

from _f3_13 import FIXED, OTHER, READ, tint

from chb.figlib import FULL, figure


@figure("f3-13-problem-coil-twice", size=(FULL, 2.3), kind="apparatus",
        alt="Two drawings of one coil in one magnet. (a) A weight m rests on the coil, and a current I holds it. (b) The weight is gone, the coil moves up with the speed "
            "v, and a voltage U can be measured at its ends.")
def problem_coil_twice(c):
    for x, head in ((3.0, "(a) hold the weight"), (9.8, "(b) move the coil")):
        c.text((x, 5.0), head, pos="center")
        for side in (-1, 1):
            a, b = x + side * 1.25, x + side * 2.0
            c.polygon([(a, 0.4), (b, 0.4), (b, 2.9), (a, 2.9)], fill=tint(FIXED, 0.5), color=FIXED, width=0.8)
        for k in range(5):
            c.segment((x - 0.95, 2.35 - 0.3 * k), (x + 0.95, 2.35 - 0.3 * k), color=OTHER, width=2.2)
        c.segment((x, 2.45), (x, 3.0), width=0.9)
    c.segment((2.2, 3.0), (3.8, 3.0), width=1.2)
    c.polygon([(2.6, 3.0), (3.4, 3.0), (3.4, 3.75), (2.6, 3.75)], fill=tint("#475569", 0.5), color="ink", width=0.8)
    c.label((3.0, 3.37), "m", pos="center")
    c.arrow((4.2, 3.9), (4.2, 3.05), color=READ, width=1.1)
    c.label((4.3, 3.5), "m g", pos="right", gap=0, color=READ)
    c.label((0.75, 1.7), "I", pos="center", color=OTHER)
    c.arrow((9.8, 3.0), (9.8, 4.2), color=READ, width=1.1)
    c.label((9.95, 3.7), "v", pos="right", gap=0, color=READ)
    c.label((7.5, 1.7), "U", pos="center", color=OTHER)
    c.text((3.0, -0.05), "one magnet", pos="center", color=FIXED)
    c.text((9.8, -0.05), "the same magnet", pos="center", color=FIXED)
    c.view(0, 13.3, -0.3, 5.3)
