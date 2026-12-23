"""S2, Chapter 5, fig:stm-cloud-near. The white cloud at the kettle, and a part of it as a lens would show it: tiny drops."""

from _s2 import TABLE, Art, ground, lens, oval, page
from _s2_05 import drops
from _s2_steam import DRIFT, SPOUT, kettle, whitecloud

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-cloud-near", size=(FULL, 2.9), kind="drawing",
        alt="On the left a kettle with a gap at its spout and a white cloud after the gap. On the right a large lens shows a part of the white cloud: many round "
            "clear drops of water with air between them. No person is near the kettle.")
def cloud_near(c):
    page(c, FULL, 2.9)
    ground(c, 0.05, 0.05, 13.41, 7.31, floor=1.1, under=TABLE)
    k = Art(c, (1.4, 0.8), 0.85)
    kettle(k)
    whitecloud(k.sub((SPOUT[0] + 1.0, SPOUT[1] + 0.8), 1.0), DRIFT)
    a = Art(c, (9.0, 4.3))
    for q in ((-1.55, 1.65), (-1.95, -1.15)):
        a.stroke([(-3.85, -0.85), q], "#5B4632", 1.5, soft=False)
    a.shape(oval((0, 0), 2.25, 2.25, n=80), "#EEF1F4", None)
    drops(a, 2.25, seed=4, size=(0.1, 0.22), n=62)
    lens(c, (9.0, 4.3), 2.25, handle=-32)
