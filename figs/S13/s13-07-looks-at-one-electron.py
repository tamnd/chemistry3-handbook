"""S13, Chapter 7, fig:roo-looks-at-one-electron. 1, 10 and 100 looks at hydrogen."""

import math

from _s13_07 import field, looks, page, speckle, spot

from chb.figlib import FULL, figure

SEED = 977014655                # a small seed puts the first dot on the nucleus
DOTS = [(y, z) for _, y, z in looks(140, SEED) if max(abs(y), abs(z)) < 0.24][:100]
assert len(DOTS) == 100 and math.hypot(*DOTS[0]) > 0.03, "the first dot must not lie under the nucleus"


@figure("s13-07-looks-at-one-electron", size=(FULL, 1.9), kind="drawing",
        alt="Three square frames with a small red nucleus in the middle. The first has one blue dot, the second ten and the third a "
            "hundred. The hundred dots stand closer together near the middle, and no line joins them.")
def some_looks(c):
    page(c, FULL, 1.9)
    w, s = 4.0, 8.0
    for k, n in enumerate((1, 10, 100)):
        x = 0.1 + k * 4.63
        field(c, x, 0.72, w, w)
        speckle(c, ((x + w / 2 + s * y, 0.72 + w / 2 + s * z) for y, z in DOTS[:n]), size=(4.0, 3.2, 2.2)[k])
        spot(c, x + w / 2, 0.72 + w / 2, 0.07)
        c.text((x + w / 2, 0.3), "1 look" if n == 1 else f"{n} looks", pos="center")
