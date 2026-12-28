"""M3, Chapter 2, Section 2.6. Balls of one size and a flat cut."""

# names
import math

from _m3 import CERAMIC, CRACK, GREY, page, says, words

from chb.figlib import BACK, FULL, LABEL, figure, tint
# end

H = 2.5


@figure("m3-02-flat-cut-hides", size=(FULL, H), kind="drawing",
        alt="Above, seven balls of one size at different heights seen from the side, with a level line through them. Below, the circles that the cut shows from above. They have many sizes, and the largest is as wide as the ball. One ball is not touched and shows no circle.")
def draw(c):
    page(c, FULL, H)
    R, Y = 0.72, 4.45
    words(c, 0.1, 5.75, "from the side", pos="right", colour="mutedtext")
    words(c, 0.1, 2.75, "the cut from above", pos="right", colour="mutedtext")
    for k, h in enumerate((0.0, 0.42, -0.62, 0.68, -0.3, 0.95, 0.55)):
        x = 1.5 + 1.78 * k
        c.circle((x, Y + h), R, fill=tint(CERAMIC, 0.75), color=CERAMIC, width=1.1)
        if abs(h) < R:
            r = math.sqrt(R * R - h * h)
            for u in (x - r, x + r):
                c.segment((u, Y), (u, 1.7), color=GREY, width=0.6, dash="dotted", layer=BACK)
            c.segment((x - r, Y), (x + r, Y), color=CRACK, width=2.2, layer=LABEL)
            c.circle((x, 1.7), r, fill=tint(CERAMIC, 0.55), color=CERAMIC, width=1.1)
        else:
            words(c, x, 1.7, ["nothing", "to see"], colour="mutedtext")
    c.segment((0.3, Y), (13.16, Y), color=CRACK, width=1.0, dash="dashed")
    says(c, 13.35, 0.3, "computed, all balls have one radius")
