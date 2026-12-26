"""P6, Chapter 10, fig:vir-two-blocks. The room and the gain of a place, as two blocks."""

from _p6_10 import FACTOR, FULL, GREY, SMALL, WELL, exp, page, rect, tint, words

from chb.figlib import figure


@figure("p6-10-area-as-two-blocks", size=(FULL, 3.0), kind="drawing",
        alt="On the left a grey ball with the words minus one for each place. On the right a coloured shell around an empty "
            "middle with plus 0.36 for each place. Under them two blocks on one line: a narrow deep one with the width 1 and "
            "the depth 1, and a wide flat one with the width 3.9 and the height 0.36.")
def fig(c):
    page(c, FULL, 3.0)
    gain, room = exp(WELL[2] / 300) - 1, WELL[1] ** 3 - 1
    assert (f"{gain:.2f}", f"{room:.1f}", f"{gain * room:.2f}") == ("0.36", "3.9", "1.42")
    c.circle((2.2, 5.6), 0.95, color=GREY, width=1.1, fill=tint(GREY, 0.75))
    c.circle((8.0, 5.6), 1.7 * 0.95, color=FACTOR, width=1.1, fill=tint(FACTOR, 0.72))
    c.circle((8.0, 5.6), 0.95, color=GREY, width=1.0, fill="white", dash="dashed")
    words(c, 2.2, 5.6, "−1")
    words(c, 8.0, 5.6 + 1.35 * 0.95, "+0.36", size=SMALL)
    words(c, 3.4, 6.35, "ball: each", pos="right", color=GREY)
    words(c, 3.4, 5.9, "place loses 1", pos="right", color=GREY)
    words(c, 9.9, 6.35, "shell: each", pos="right", color=FACTOR)
    words(c, 9.9, 5.9, "place wins 0.36", pos="right", color=FACTOR)
    x0, y0, u = 1.2, 2.5, 1.75
    rect(c, x0, y0 - u, x0 + u, y0, color=GREY, fill=GREY, k=0.75)
    for i in range(1, 11):
        c.segment((x0 + 0.16 * i, y0 - u), (x0 + 0.16 * i, y0), color=GREY, width=0.5)
    rect(c, x0 + u, y0, x0 + u + room * u, y0 + gain * u, color=FACTOR, fill=FACTOR, k=0.7)
    c.segment((x0 - 0.3, y0), (x0 + u + room * u + 0.4, y0), width=1.0)
    words(c, x0 + 2 * u + 0.2, y0 - 0.95, "room 1, area −1", color=GREY)
    words(c, x0 + u + room * u / 2, y0 - 0.3, "room 3.9 times as large, area +1.42", color=FACTOR)
    words(c, 10.2, y0 - 1.35, "width: room", pos="right", size=SMALL)
    words(c, 10.2, y0 - 1.75, "height: gain of a place", pos="right", size=SMALL)
