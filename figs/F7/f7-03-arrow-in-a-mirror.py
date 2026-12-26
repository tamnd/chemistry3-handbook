"""F7, Chapter 3, fig:fbd-in-a-mirror. Three arrows and a mirror that is seen from its edge."""

from _f7 import MIRROR
from _f7_03 import GHOST, RED, page, tag

from chb.figlib import WIDE, figure


@figure("f7-03-arrow-in-a-mirror", size=(WIDE, 1.9), kind="drawing",
        alt="Three pictures with an upright broken line, the edge of a mirror. First: an arrow in the mirror stays, green hook. Second: an arrow to the right across the mirror becomes an arrow to the left, red cross. Third: a slanted arrow up and to the right becomes an arrow up and to the left; its upright part is the same and its part across is turned around, red cross.")
def three(c):
    page(c, WIDE, 1.9)
    for k, (x, tip) in enumerate(((1.7, (0, 1.6)), (5.3, (1.3, 0)), (9.1, (1.15, 1.15)))):
        o = (x, 1.75)
        c.segment((x, 0.85), (x, 4.0), color=MIRROR, width=1.6, dash="dashed")
        if k == 2:
            for s in (1, -1):
                c.segment((x + s * tip[0], o[1] + tip[1]), (x + s * tip[0], o[1]), color="muted", width=0.8, dash="dotted")
                c.segment(o, (x + s * tip[0], o[1]), color="muted", width=0.8, dash="dotted")
        if k:
            c.arrow(o, (x - tip[0], o[1] + tip[1]), color=GHOST, width=2.0)
        c.arrow(o, (x + tip[0], o[1] + tip[1]), color=RED, width=2.4)
        tag(c, (x + 1.1, 4.0), k == 0, 0.2)
        c.text((x, 0.35), ("in the mirror", "across it", "at a slant")[k], size="small")
