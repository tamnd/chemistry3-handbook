"""S2, Chapter 11, fig:jrn-twenty-drops. Twenty drops on the map after three steps."""

from _s2 import MAIN, box, page
from _s2_11 import drops_at, land, mark

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-twenty-drops", size=(FULL, 3.15), kind="drawing",
        alt="The map with twenty drops. Fourteen drops are in the sea. Two are in the air and have dashed lines, because nobody can see them. Two are in "
            "the cloud, and two are in the river. The hill has none. A sign says: 20 drops.")
def twenty_drops(c):
    page(c, FULL, 3.15)
    land(c)
    drops_at(c, {"sea": 14, "air": 2, "cloud": 2, "river": 2})
    mark(c, (2.0, 7.2), "20 drops")
    c.path(box(0.05, 0.05, 13.4, 7.9, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
