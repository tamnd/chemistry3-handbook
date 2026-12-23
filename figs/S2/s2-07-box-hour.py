"""S2, Chapter 7, fig:rai-box-hour. The box four times: a dry lid, small drops, larger drops, a drop that falls."""

from _s2 import CM, TABLE, Art, box, ground, page, strip
from _s2_07 import JOINED, SMALL, rainbox
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-box-hour", size=(FULL, 1.4), kind="drawing",
        alt="The same box in four pictures. One: the lid is dry, and dashed arrows go up from the water. Two: many small drops hang under the lid. "
            "Three: there are fewer drops, and they are larger. Four: a large drop falls into the water.")
def box_hour(c):
    page(c, FULL, 1.4)
    bs = strip(c, 4, FULL, 1.4)
    states = [{"arrows": (-0.9, 0.0, 0.9)}, {"drops": SMALL}, {"drops": JOINED}, {"drops": [d for d in JOINED if d[1] < 0.2], "falling": [(0.8, 1.2, 0.18)], "ring": -0.3}]
    for (x0, y0, x1, _), state in zip(bs, states, strict=True):
        ground(c, x0, y0, x1, y0 + 3.4, floor=y0 + 0.9, wall=None, under=TABLE)
        rainbox(Art(c, ((x0 + x1) / 2, y0 + 0.5), 0.72), "cool", **state)
        c.path(box(x0, y0, x1, y0 + CM * 1.4 - 0.1, 0.3), closed=True, color="#C9B99C", width=1.0)
