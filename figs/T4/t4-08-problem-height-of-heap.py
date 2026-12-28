"""T4, Chapter 8: a heap on a square piece of land from the side"""

from _t4_08 import GREY, ground, GYPSUM_INK, heap, page, says, tint, words, WRONG

from chb.figlib import FULL, figure

H = 2.4


@figure("t4-08-problem-height-of-heap", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A heap from the side, its foot 1000 metres wide. The slopes are flat: 3 metres to the side for each metre up. The height at the peak is marked with a question mark.")
def f(c):
    page(c, FULL, H)
    ground(c, 0.3, 13.2, 1.7)
    c.polygon([(1.2, 1.7), (6.7, 5.0), (12.2, 1.7)], fill=tint(GYPSUM_INK, 0.8), color=GYPSUM_INK, width=1.3)
    c.segment((6.7, 1.7), (6.7, 5.0), color=WRONG, width=1.2, dash="dashed")
    words(c, 6.95, 3.0, r"\Large ?", pos="right", colour=WRONG)
    c.path([(1.2, 1.2), (12.2, 1.2)], color=GREY, width=1.0, arrow="<->")
    words(c, 6.7, 0.8, "1000 m, and as much the other way", colour=GREY)
    c.path([(2.7, 2.6), (4.2, 2.6), (4.2, 3.5)], color="ink", width=1.2)
    words(c, 3.45, 2.3, "3 m")
    words(c, 4.35, 3.0, "1 m", pos="right")
    says(c, 13.3, 0.35, "invented, the height is drawn too large")
