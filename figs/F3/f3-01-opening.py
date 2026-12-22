"""F3, Chapter 1, fig:val-opening. A stack of sheets under a ruler with millimetres, drawn eight times as large as it is."""

from _f3_01 import MEAN, READ, STACKS, tint

from chb.figlib import FULL, figure

THICK = STACKS[0][2]                                   # mm, the first stack of B. G.
SHOWN = 40                                             # lines drawn for the 160 sheets, one for every fourth sheet
assert THICK == 12.4


@figure("f3-01-opening", size=(FULL, 2.3), kind="apparatus",
        alt="The edge of a stack of paper, standing, with a ruler along it. The marks of the ruler are numbered from 0 to 15 "
            "millimetres. The stack begins at 0 and ends between 12 and 13, a little before the middle. An arrow points to the "
            "end and says 12.4.")
def opening(c):
    c.polygon([(0, 2.1), (THICK, 2.1), (THICK, 5.4), (0, 5.4)], width=0.9, fill=tint(READ, 0.85))
    for k in range(1, SHOWN):
        x = THICK * k / SHOWN
        c.segment((x, 2.1), (x, 5.4), color=READ, width=0.35)
    c.polygon([(-0.9, 0), (16.9, 0), (16.9, 2.0), (-0.9, 2.0)], width=0.9, fill="white")
    for k in range(16):
        c.segment((k, 2.0), (k, 2.0 - (0.75 if k % 5 == 0 else 0.5)), width=0.7)
        if k % 5 == 0 or k in (12, 13):
            c.label((k, 0.75), str(k), pos="center")
    c.text((16.6, 0.75), "mm", pos="left", gap=0)
    c.segment((THICK, 2.1), (THICK, 6.1), color=MEAN, width=0.9, dash="dashed")
    c.text((THICK + 0.2, 5.6), "12.4 mm", pos="right", gap=0, color=MEAN)
    c.text((THICK / 2, 5.95), "160 sheets", pos="center", color=READ)
