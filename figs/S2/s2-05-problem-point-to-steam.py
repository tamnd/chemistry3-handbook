"""S2, Chapter 5, fig:stm-problem-point-to-steam. A kettle with three rings: A on the white cloud, B on the gap, C on the handle."""

from _s2 import TABLE, Art, ground, page
from _s2_steam import DRIFT, SPOUT, kettle, ring, tag, whitecloud

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-problem-point-to-steam", size=(FULL, 2.7), kind="drawing",
        alt="A kettle with a white cloud and three rings. Ring A is round the white cloud. Ring B is round the empty place between the spout and the cloud. Ring C is round the "
            "wooden handle on the top of the kettle.")
def problem_point_to_steam(c):
    page(c, FULL, 2.7)
    ground(c, 0.05, 0.05, 13.41, 6.81, floor=1.0, under=TABLE)
    k = Art(c, (4.1, 0.7), 1.35)
    kettle(k)
    whitecloud(k.sub((SPOUT[0] + 1.1, SPOUT[1] + 0.72), 0.95), DRIFT[:7])
    for p, r, t, words in (((9.35, 4.8), 1.38, (11.45, 4.8), "A"), ((7.32, 3.92), 0.6, (7.75, 2.6), "B"), ((4.1, 4.62), 0.62, (2.7, 5.1), "C")):
        ring(c, p, r)
        tag(Art(c), t, words)
