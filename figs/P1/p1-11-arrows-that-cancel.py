"""P1, Chapter 11, fig:sha-arrows-that-cancel. Three bends of a molecule AX2, and the sum of its two arrows. The still
picture of interactive/arrows-that-cancel."""

import math

from _p1_11c import two

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SIZE = 1.51                                                 # debye, the arrow of an O-H bond in water


@figure("p1-11-arrows-that-cancel", size=(FULL, 2.6), panels=3, kind="particles",
        alt="A molecule A X two with the angles 180, 120 and 104.5 degrees. Below each one its two arrows are put tip to "
            "tail. At 180 degrees they lead back to the start and the sum is zero. At 120 degrees the sum is 1.51 debye, as "
            "long as one arrow. At 104.5 degrees it is 1.85 debye.")
def arrows_that_cancel(*panels):
    for c, angle in zip(panels, (180, 120, 104.5), strict=True):
        c.view(-1.75, 1.75, -3.6, 0.75)
        half = math.radians(angle / 2)
        way = [(-math.sin(half), -math.cos(half)), (math.sin(half), -math.cos(half))]
        for x, y in way:
            c.segment((0, 0), (1.3 * x, 1.3 * y), width=2.4, color="muted")
        c.circle((0, 0), 0.3, fill="white")
        c.text((0, 0), "A", pos="center")
        for x, y in way:
            c.circle((1.3 * x, 1.3 * y), 0.24, fill="white")
            c.text((1.3 * x, 1.3 * y), "X", pos="center")
        total = two(SIZE, angle)
        unit = 0.75                                         # one debye on the page
        steps = [(unit * SIZE * x, unit * SIZE * y) for x, y in way]
        if angle == 180:                                    # drawn a little apart, so that both can be seen
            c.arrow((0.55, -2.0), (0.55 - unit * SIZE, -2.0))
            c.arrow((0.55 - unit * SIZE, -2.2), (0.55, -2.2))
            c.point((0.55, -2.1), r=2.2, color="accent")
        else:
            end = ph.tip_to_tail(c, (0.25, -1.45), steps)
            assert abs(math.hypot(*end) - unit * total) < 1e-9
        c.text((0, -3.35), f"sum {total:.2f} D" if angle != 180 else "sum 0", pos="center", color="accent")
        c.caption = f"{angle:g}°"
