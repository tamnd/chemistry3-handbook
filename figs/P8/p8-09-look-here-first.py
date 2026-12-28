"""P8, Chapter 9: one molecule with its head area, its length and its volume."""

from _p8_09 import EDGE, FULL, GREY, HEAD, TAIL, cone, figure, page, pool, sign, soap, tint, turn, words


@figure("p8-09-look-here-first", size=(FULL * 0.95, 2.35), kind="drawing",
        alt="On the left a molecule: a red ball with a minus, its head, and a yellow zigzag, its tail. On the right the room that it "
            "takes: a yellow cone with its point at the end of the tail. Its wide end is the head area a, its height is the length l, "
            "and what it holds is the volume v. The water is on the side of the head.")
def look(c):
    page(c, FULL * 0.95, 2.35)
    soap(c, (1.0, 4.5), 0, -1, 3.6, 0.36, corners=12, swing=0.14, width=2.2)
    words(c, 0.4, 5.4, "head", pos="right", colour=HEAD)
    words(c, 2.9, 5.0, "tail with twelve carbons", colour=TAIL)
    words(c, 2.75, 2.9, ["Its tail bends and turns.", "On average it takes the room", "that is drawn on the right."], colour="mutedtext")
    pool(c, 10.4, 0.55, 12.6, 5.75, skin=False)
    c.segment((10.4, 0.55), (10.4, 5.75), color=EDGE, width=1.0)
    tip = (6.0, 3.2)
    cone(c, tip, 0, 4.4, 0.0, 2.9, heads=False)
    c.circle((10.4, 3.2), 0.36, fill=HEAD, color="white", width=0.6)
    sign(c, (10.4, 3.2), 0.2, -1)
    c.path([turn(tip, 0, 0.1, -1.95), turn(tip, 0, 4.4, -1.95)], arrow="<->", color="ink", width=1.0)
    words(c, 8.2, 0.85, "length $l$")
    c.path([(10.95, 1.78), (10.95, 4.62)], arrow="<->", color="ink", width=1.0)
    words(c, 11.1, 3.2, ["area $a$", "for the", "head"], pos="right")
    words(c, 8.75, 3.2, "volume $v$")
    words(c, 11.5, 5.35, "water", colour=EDGE)
    words(c, 7.1, 5.35, "inside: oily", colour=GREY)
    c.path([(6.0, 3.2), (6.0, 1.3)], color=tint(GREY, 0.4), width=0.6, dash="dashed")
