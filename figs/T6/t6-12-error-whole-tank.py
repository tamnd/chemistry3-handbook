"""T6, Chapter 12, Section 12.8. Where a fast reaction takes place."""

from _t6 import LINE, cross, hook, page, rect, says, tint, words
from _t6_12 import REACT, bubble, liquid

from chb.figlib import FILL, FULL, figure

H = 2.6


@figure("t6-12-error-whole-tank", size=(FULL, H), kind="drawing",
        alt="Two tanks with the same bubbles. On the left, with a cross, the whole liquid is green. On the right, with a hook, only thin rings around the bubbles are green and the rest is pale blue.")
def way(c):
    page(c, FULL, H)
    spots = [(1.1, 1.6, 0.42), (2.6, 1.9, 0.34), (4.2, 1.5, 0.4), (5.2, 2.7, 0.33), (3.5, 3.1, 0.42), (1.9, 3.3, 0.32), (0.9, 4.1, 0.36), (2.7, 4.5, 0.34), (4.6, 4.2, 0.4)]
    for i, x0 in enumerate((0.3, 7.2)):
        liquid(c, x0, 0.85, x0 + 6.0, 5.1)
        if i == 0:
            rect(c, x0, 0.85, x0 + 6.0, 5.1, colour=None, width=0, fill=tint(REACT, 0.45), layer=FILL)
        c.path([(x0, 5.6), (x0, 0.85), (x0 + 6.0, 0.85), (x0 + 6.0, 5.6)], color=LINE, width=2.0)
        for x, y, r in spots:
            if i == 1:
                c.circle((x0 + x, y), r + 0.09, fill=tint(REACT, 0.1), color=REACT, width=0.5, layer=FILL)
            bubble(c, x0 + x, y, r)
        words(c, x0 + 3.2, 6.05, ("the idea: everywhere", "the truth: at the skin")[i])
        (cross if i == 0 else hook)(c, x0 + 0.55, 6.05)
    rect(c, 0.3, 0.2, 0.7, 0.5, colour=None, width=0, fill=tint(REACT, 0.45))
    words(c, 0.8, 0.35, "Here it reacts.", pos="right")
    says(c, 13.35, 0.35, "drawn, the rings far too thick")
