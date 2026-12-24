"""F7, Chapter 6, fig:chr-wheel. A clock beside a mirror, over a mirror and facing a mirror."""

from _f7 import MIRROR, page
from _f7_06 import clock, tint

from chb.figlib import FULL, figure

SILVER = tint(MIRROR, 0.75)


@figure("f7-06-wheel-in-a-mirror", size=(FULL, 2.9), kind="drawing",
        alt="Three cases. In the first a clock lies on a table and is seen from above. An upright mirror stands behind it, drawn as a line. The picture behind the mirror has its 12 at the near side, and its hands run against the clock. In the second the mirror lies flat under the clock, and in the third the clock stands and looks into the mirror. In both of these the bent arrows of clock and picture point the same way.")
def cases(c):
    page(c, FULL, 2.9)
    c.segment((0.5, 3.95), (4.1, 3.95), color=MIRROR, width=2.4)
    clock(c, (2.3, 2.5), 0.95)
    clock(c, (2.3, 5.4), 0.95, squash=(1.0, -1.0), faint=True)
    c.text((2.3, 0.95), "the mirror stands")
    c.text((2.3, 0.45), "behind the clock")
    x = 6.75
    c.path([(x - 1.75, 3.3), (x + 1.35, 3.3), (x + 1.75, 4.5), (x - 1.35, 4.5)], closed=True, color=MIRROR, fill=SILVER, width=1.4)
    clock(c, (x, 5.5), 0.95, squash=(1.0, 0.38), numbers=False)
    clock(c, (x, 2.3), 0.95, squash=(1.0, 0.38), numbers=False, faint=True)
    c.text((x, 0.95), "the mirror lies")
    c.text((x, 0.45), "under the clock")
    x = 11.2
    c.path([(x - 0.35, 2.2), (x + 0.35, 2.7), (x + 0.35, 5.8), (x - 0.35, 5.3)], closed=True, color=MIRROR, fill=SILVER, width=1.4)
    clock(c, (x - 1.35, 4.0), 0.95, squash=(0.38, 1.0), numbers=False)
    clock(c, (x + 1.35, 4.0), 0.95, squash=(0.38, 1.0), numbers=False, faint=True)
    c.text((x, 0.95), "the clock looks")
    c.text((x, 0.45), "into the mirror")
