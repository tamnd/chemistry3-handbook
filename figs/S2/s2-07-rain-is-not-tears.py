"""S2, Chapter 7, fig:rai-rain-is-not-tears. A drop as many pictures show it, a small round drop of rain, a large one that is flat at the foot."""

from _s2 import SKY, Art, page, spline, strip
from _s2_07 import fall, sheet
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-rain-is-not-tears", size=(FULL, 2.0), kind="drawing",
        alt="Three pictures. One: a sheet of paper with a drawn drop that has a thin tip at the top. Two: a small drop of rain, round like a ball. "
            "Three: a large drop of rain, round at the top and flat at the bottom, like a bun.")
def rain_is_not_tears(c):
    page(c, FULL, 2.0)
    bs = strip(c, 3, FULL, 2.0, wall=SKY)
    ps = [Art(c, ((x0 + x1) / 2, y0 + 2.2), 1.0) for x0, y0, x1, _ in bs]
    q = Art(c, ps[0].at, 1.0, turn=4)
    sheet(q, 1.25, 1.5)
    q.c.path(q.T(spline([(0, 1.1), (0.35, 0.35), (0.62, -0.2), (0.45, -0.75), (0, -0.95), (-0.45, -0.75), (-0.62, -0.2), (-0.35, 0.35)])), closed=True, color="#2F6DB5", width=2.6)
    fall(ps[1], 0, 0, 0.45)
    fall(ps[2], 0, 0, 1.0, bun=1.0)
