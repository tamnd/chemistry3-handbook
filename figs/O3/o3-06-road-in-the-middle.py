"""O3, Chapter 6: road in the middle."""

from _o3_06 import GREY, Land, page, the_map, words

from chb.figlib import FULL, figure


@figure("o3-06-road-in-the-middle", size=(FULL, 2.45), aspect="auto", kind="phase-map",
        alt="Three square maps with a road from the start below left to the alkene above right. Left: the ring lies toward the upper left corner, C-X "
            "is ahead. Middle: the ring lies near the diagonal. Right: the ring lies toward the lower right corner, C-H is ahead.")
def road_in_the_middle(c):
    page(c, FULL, 2.45)
    for k, (d, e, name) in enumerate(((50, 0, "C$-$X is ahead"), (0, 0, "both keep step"), (0, 50, "C$-$H is ahead"))):
        x0 = 0.75 + 4.45 * k
        at = the_map(c, x0, 0.95, 3.7, Land(d, e), corners=False)
        c.segment(at(0, 0), at(1, 1), color=GREY, width=0.6, dash="dashed")
        words(c, x0 + 1.85, 5.05, name)
        words(c, x0 + 1.85, 5.6, ("nearer to the cation", "", "nearer to the carbanion")[k], "mutedtext")
