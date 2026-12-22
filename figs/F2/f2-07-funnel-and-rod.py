"""F2, Chapter 7, fig:cry-funnel-and-rod. A funnel at work, with four habits that can be seen."""

from _f2_05 import tilted
from _f2_07 import DEEP, STEEL, WATER, bed, beaker, cone, funnel, mark, rod

from chb.figlib import WIDE, figure

EDGE = 0.56 + 5.5 * 0.8660254                              # the height of the edge of the paper over the tip of the cone
LEVEL = EDGE - 1.2                                         # a finger is more than a centimetre wide


@figure("f2-07-funnel-and-rod", size=(WIDE, 3.2), kind="apparatus",
        alt="A beaker at the top right is tilted and pours along a glass rod. The rod ends over the left side of the paper in a funnel, where the paper has three layers. The liquid in the "
            "cone stands more than a centimetre below the edge of the paper. The stem of the funnel touches the inner wall of the beaker below, and clear filtrate stands there.")
def work(c):
    c.view(-14, 14.8, -7.4, 12.8)
    c.segment((12.6, -7.0), (12.6, 12.2), color=STEEL, width=3.0)
    c.segment((10.6, -7.05), (14.4, -7.05), color=STEEL, width=4.0)
    c.segment((2.0, 3.0), (12.6, 3.0), color=STEEL, width=2.4)
    c.path(cone((0, 0), LEVEL - 0.65, inset=0.65), closed=True, color=None, fill=DEEP)
    c.segment((-(LEVEL - 0.65) * 0.577, LEVEL), ((LEVEL - 0.65) * 0.577, LEVEL), color=WATER, width=0.8)
    bed(c, (0, 0), 1.6, n=60)
    funnel(c, (0, 0))
    beaker(c, (-2.62, -7.0), 6.0, 6.0, 1.7)
    c.path([(0.33, -5.3), (0.33, 0.5)], color=WATER, width=1.4)
    tilted(c, (1.35, 7.7), 72)
    rod(c, (-1.75, 4.35), (3.1, 12.4))
    c.path([(1.2, 7.75), (0.7, 7.95), (-1.65, 4.05), (-1.6, 3.5)], color=WATER, width=1.6)
    for p, k in (((-3.9, 8.0), "1"), ((-5.2, 4.7), "2"), ((4.6, 5.0), "3"), ((2.3, -3.6), "4")):
        mark(c, p, k, r=0.62)
    c.segment((-3.3, 8.0), (0.3, 7.6), color="muted", width=0.6)
    c.segment((-4.6, 4.6), (-2.75, 4.1), color="muted", width=0.6)
    c.segment((4.0, 4.9), (2.0, LEVEL), color="muted", width=0.6)
    c.segment((1.7, -3.8), (0.5, -4.8), color="muted", width=0.6)
    c.text((-4.6, 8.0), "along a rod", pos="left", gap=2, size="small")
    c.text((-5.9, 4.7), "to three layers", pos="left", gap=2, size="small")
    c.text((5.3, 5.2), "below the edge", pos="right", gap=2, size="small")
    c.text((3.0, -3.6), "stem at the wall", pos="right", gap=2, size="small")
