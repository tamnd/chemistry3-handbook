"""O3, Chapter 13: lab marble on a fork."""

from _o3_13 import GREY, IN, INK, OUT, page, words
from chb.figlib import FULL, figure, tint


@figure("o3-13-lab-marble-on-a-fork", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A sheet of cardboard seen from above, tilted, with its upper edge on a book. A full line runs from the middle of the "
            "upper edge to the centre. Two full lines go from there to the lower corners, and a dashed line between them runs "
            "down. A small paper gutter with a marble lies at the top. A rolled towel lies round the lower end.")
def lab_marble_on_a_fork(c):
    page(c, FULL, 3.1)
    c.rounded_rect(4.0, 6.75, 9.4, 7.5, 0.08, color=INK, width=1.0, fill=tint(OUT, 0.8), layer=0)
    words(c, 9.6, 7.1, "book under the upper edge", pos="right")
    c.path([(4.2, 7.0), (9.2, 7.0), (9.2, 1.4), (4.2, 1.4)], closed=True, color=INK, width=1.2, fill="#F3EBDD", layer=1)
    c.segment((6.7, 7.0), (6.7, 4.2), color=IN, width=1.8)
    c.segment((6.7, 4.2), (4.2, 1.4), color=IN, width=1.8)
    c.segment((6.7, 4.2), (9.2, 1.4), color=IN, width=1.8)
    c.segment((6.7, 4.2), (6.7, 1.4), color=OUT, width=1.8, dash="dashed")
    c.path([(3.75, 3.0), (3.75, 0.95), (9.65, 0.95), (9.65, 3.0)], color="#7C9CB5", width=9.0, smooth=False)
    c.path([(6.45, 6.7), (6.45, 5.75), (6.95, 5.75), (6.95, 6.7)], closed=True, color=GREY, width=1.0, fill="white")
    c.circle((6.7, 6.25), 0.19, fill="#0F6868", color="white", width=0.8, layer=3)
    c.arrow((6.7, 5.7), (6.7, 4.7), color=INK, width=1.2)
    words(c, 9.95, 6.25, "marble in a paper gutter", pos="right")
    c.segment((9.85, 6.25), (7.05, 6.25), color=GREY, width=0.6)
    words(c, 9.95, 5.0, "first valley", IN, pos="right")
    c.segment((9.85, 5.0), (6.8, 5.0), color=GREY, width=0.6)
    words(c, 0.2, 3.3, "valley to the left", IN, pos="right")
    c.segment((3.05, 3.3), (5.75, 3.2), color=GREY, width=0.6)
    words(c, 9.95, 3.6, "valley to the right", IN, pos="right")
    c.segment((9.85, 3.6), (7.35, 3.5), color=GREY, width=0.6)
    words(c, 9.95, 2.3, "ridge", OUT, pos="right")
    c.segment((9.85, 2.3), (6.8, 2.3), color=GREY, width=0.6)
    words(c, 6.7, 0.35, "rolled towel round the lower end")
