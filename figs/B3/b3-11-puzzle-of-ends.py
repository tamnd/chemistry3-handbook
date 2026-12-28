"""B3, Chapter 11, fig:gtl-puzzle. The strips 1, 4 and 7 of the paper lab, and strip 4 after half a turn: its ends are those of strip 7."""

import math

from _b3 import EDGE, page
from _b3_01 import words
from _b3_11 import SEAM, block
from chb.figlib import FULL, figure

W, H, P = 4.9, 1.0, 0.33
ENDS = {1: ("AATT", "TTAA"), 4: ("AATT", "CTAG"), 7: ("GATC", "TTAA")}      # left above, right below, as they stand on the page


def turned(ends):
    """Half a turn: the right end below comes to the left above and is read from the other side."""
    left, right = ends
    return right[::-1], left[::-1]


assert turned(ENDS[4]) == ENDS[7] and turned(ENDS[1]) == ENDS[1]


def strip(c, x, y, name, ends, back=False):
    block(c, x, x + W, y, y + H, "#FFFFFF", EDGE, 1.0)
    block(c, x + 4 * P + 0.12, x + W - 4 * P - 0.12, y, y + H, "#E5E7EB", None)
    c.segment((x, y + H / 2), (x + W, y + H / 2), color=EDGE, width=0.8)
    for k in range(4):
        words(c, x + 0.08 + (k + 0.5) * P, y + 0.75 * H, ends[0][k])
        words(c, x + W - 0.08 - (3.5 - k) * P, y + 0.25 * H, ends[1][k])
    m = x + W / 2
    c.circle((m, y + H / 2), 0.27, fill="#FFFFFF", color=EDGE, width=0.8)
    words(c, m, y + H / 2, name)
    a, b = (m - 0.35, m - 0.95) if back else (m + 0.35, m + 0.95)
    c.arrow((a, y + H / 2), (b, y + H / 2), color=SEAM, width=1.4)


@figure("b3-11-puzzle-of-ends", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four paper strips. Strip 1 has AATT above on the left and TTAA below on the right. Strip 7 has GATC above on the left and TTAA below on the right. Strip 4 has AATT above and CTAG below. After half a turn strip 4 has GATC above on the left and TTAA below on the right, and its arrow points to the left.")
def puzzle(c):
    page(c, FULL, 1.75)
    strip(c, 0.3, 3.0, "1", ENDS[1])
    strip(c, 8.25, 3.0, "7", ENDS[7])
    strip(c, 0.3, 0.7, "4", ENDS[4])
    strip(c, 8.25, 0.7, "4", turned(ENDS[4]), True)
    c.path([(5.6 + 1.05 - 0.75 * math.cos(math.pi * k / 20), 1.2 + 0.55 * math.sin(math.pi * k / 20)) for k in range(18)], color="ink", width=1.2)
    c.arrow((7.32, 1.45), (7.42, 1.22), color="ink", width=1.2)
    words(c, 6.72, 0.85, "half a turn")
    words(c, 10.7, 2.35, "the same ends as strip 7", colour="mutedtext")
