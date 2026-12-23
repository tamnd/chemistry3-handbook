"""E1, Chapter 12, fig:pil-solution-below-two. The gap to two spoons is halved in each hour."""

from _e1 import page
from _e1_12 import ACTIVE, block, tint, words

from chb.figlib import FULL, figure

GAPS = [0.5 ** k for k in range(6)]
LEVEL = 1.0
for _g in GAPS[1:]:
    LEVEL = LEVEL / 2 + 1
    assert abs((2 - LEVEL) - _g) < 1e-12
NAMES = ("1", "1/2", "1/4", "1/8", "1/16", "1/32")


@figure("e1-12-solution-below-two", size=(FULL, 1.95), kind="drawing",
        alt="Six bars, for the hours 0 to 5, each as long as two spoons. The filled part grows from 1 to 1.5, 1.75 and so on. The open part at the right end is 1, a half, a quarter, an eighth, a sixteenth and a "
            "thirty-second.")
def gaps(c):
    page(c, FULL, 1.95)
    x0, u = 1.7, 4.6
    for k, g in enumerate(GAPS):
        y = 3.95 - 0.62 * k
        block(c, x0, y - 0.2, x0 + 2 * u, y + 0.2, color="ink", width=0.7, fill="white")
        block(c, x0, y - 0.2, x0 + (2 - g) * u, y + 0.2, color=ACTIVE, width=0.7, fill=tint(ACTIVE, 0.55))
        if k:
            a = x0 + (2 - 2 * g) * u
            c.segment((a, y - 0.2), (a, y + 0.2), color=ACTIVE, width=0.7)
        words(c, x0 - 0.2, y, f"hour {k}", pos="left")
        words(c, x0 + 2 * u + 0.25, y, NAMES[k], pos="right")
    words(c, x0, 4.55, "0", color="mutedtext")
    words(c, x0 + u, 4.55, "1 spoon", color="mutedtext")
    words(c, x0 + 2 * u, 4.55, "2", color="mutedtext")
    words(c, x0 + 2 * u + 0.25, 4.55, "still open", pos="right", color="mutedtext")
