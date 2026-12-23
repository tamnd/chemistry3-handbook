"""S2, Chapter 7, fig:rai-drops-join. Two drops that hang side by side touch, and then they are one drop."""

from _s2 import Art, box, page, strip
from _s2_07 import LID, hang
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-drops-join", size=(FULL, 2.0), kind="drawing",
        alt="Three pictures of drops under a lid. One: two drops hang side by side with a gap. Two: they are larger and touch. Three: there is one "
            "drop, larger than each of the two.")
def drops_join(c):
    page(c, FULL, 2.0)
    bs = strip(c, 3, FULL, 2.0)
    for (x0, y0, x1, _), drops in zip(bs, ([(-0.62, 0.45), (0.62, 0.45)], [(-0.55, 0.56), (0.55, 0.56)], [(0.0, 0.72)]), strict=True):
        a = Art(c, ((x0 + x1) / 2, y0 + 2.95), 1.2)
        fill, line = LID["cool"]
        a.shape(box(-1.55, 0.0, 1.55, 0.3, 0.05), fill, line, 1.6)
        for x, r in drops:
            hang(a, x, 0.0, r)
