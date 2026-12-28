"""Q2, Chapter 9, fig:spr-nearest. The short way between two balls goes through a wall."""

from _q2_09 import BACK, FULL, GREY, WARN, arrow, ball, page, rect, words

from chb.figlib import figure


@figure("q2-09-nearest-copy", size=(FULL, 2.4), kind="particles",
        alt="Two square boxes side by side, the second a copy of the first. In the first box ball A lies near the left wall and ball B near the "
            "right wall. The way inside the box from B to A is long, 0.7 of the side. The way from B to the copy of A in the next box is "
            "short, 0.3 of the side.")
def fig(c):
    page(c, FULL, 2.4)
    s, x0, y0 = 4.6, 2.1, 0.9
    rect(c, x0, y0, x0 + s, y0 + s, width=1.8)
    rect(c, x0 + s, y0, x0 + 2 * s, y0 + s, color=GREY, width=0.7, layer=BACK)
    a, b = (x0 + 0.15 * s, y0 + 0.5 * s), (x0 + 0.85 * s, y0 + 0.5 * s)
    copy = (a[0] + s, a[1])
    c.path([(b[0] - 0.4, b[1]), (a[0] + 0.4, a[1])], color=GREY, width=1.2, dash="dashed")
    arrow(c, (b[0] + 0.3, b[1]), (copy[0] - 0.3, copy[1]), color=WARN, width=1.8)
    ball(c, *a, r=0.3), ball(c, *b, r=0.3), ball(c, *copy, r=0.3, k=0.86)
    words(c, a[0], a[1] + 0.6, "A"), words(c, b[0], b[1] + 0.6, "B"), words(c, copy[0] + 0.25, copy[1] + 0.6, "copy of A")
    words(c, x0 + 0.5 * s, y0 + 0.5 * s + 0.4, "0.7 of the side", color=GREY)
    words(c, x0 + s + 0.15, y0 + 0.5 * s - 0.65, "0.3 of the side", color=WARN, pos="right")
    words(c, x0 + 0.5 * s, 0.4, "the box"), words(c, x0 + 1.5 * s, 0.4, "its copy")
