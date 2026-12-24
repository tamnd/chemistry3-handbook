"""F7, Chapter 2, fig:knd-look-along. Allene and staggered ethane along the main axis, with dots at the front and rings at the back."""

from _f7 import page
from _f7_02 import along

from chb.figlib import WIDE, figure


@figure("f7-02-look-along-the-axis", size=(WIDE, 2.1), kind="drawing",
        alt="Two drawings along the main axis. Allene: two filled dots at the left and right, two rings at the top and bottom, and two dashed lines halfway between them. Ethane: three filled dots and three rings by turns around a circle, every 60 degrees, and three dashed lines, each halfway between a dot and a ring.")
def two(c):
    page(c, WIDE, 2.1)
    for x, words, front, back in ((2.75, "allene", (0, 180), (90, 270)), (8.05, "ethane", (90, 210, 330), (30, 150, 270))):
        n = len(front)
        lines = sorted({((a + b) / 2) % 180 for a in front for b in back if abs((a - b + 180) % 360 - 180) <= 180 / n and abs(a - b) <= 180 / n})
        for w in lines:                                                          # a half turn about w puts a dot from a to 2w - a, at the back
            assert {round(2 * w - a) % 360 for a in front} == set(back)
        assert len(lines) == n
        along(c, (x, 3.0), 1.25, front, back, lines=lines, dash="dashed", ends=1.55, size=0.19)
        c.text((x, 0.35), words, size="footnotesize")
    c.segment((5.4, 0.3), (5.4, 5.1), color="light", width=0.7)
