"""P3, Chapter 12, fig:ext-carbonic-acid-share. One molecule of carbonic acid among 588 of carbon dioxide."""

from _p3_12 import GREY, LEFT, RIGHT, page, tex, tint, words

from chb.figlib import FULL, MARK, figure

COLOURS = "real"
ACROSS, DOWN, ACID = 31, 19, (30, 7)
assert ACROSS * DOWN == 589


@figure("p3-12-carbonic-acid-share", size=(FULL, 2.6), kind="drawing",
        alt="A field of 589 small dots in 19 rows. All are pale blue but one, which is brown and has a ring around it. The one is carbonic acid, "
            "and the others are carbon dioxide.")
def share_of_acid(c):
    page(c, FULL, 2.6)
    step = 0.32
    for i in range(ACROSS):
        for j in range(DOWN):
            p = (0.45 + step * i, 0.4 + step * j)
            acid = (i, j) == ACID
            c.circle(p, 0.115 if not acid else 0.14, color=None, fill=RIGHT if acid else tint(LEFT, 0.5), layer=MARK)
    p = (0.45 + step * ACID[0], 0.4 + step * ACID[1])
    c.circle(p, 0.19, color=RIGHT, width=1.2, layer=MARK)
    c.segment((p[0] + 0.19, p[1]), (10.55, p[1]), color=RIGHT, width=0.9)
    c.text((10.6, p[1]), "1 " + tex("H2CO3"), pos="right", color=RIGHT, gap=2)
    c.text((10.6, 4.9), "588 " + tex("CO2"), pos="right", color=LEFT, gap=2)
