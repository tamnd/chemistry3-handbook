"""F6, Chapter 8, fig:smo-mirror. A simple crystal with a small face at the right, and its mirror image.
The interactive twin is interactive/mirror-crystals."""

from _f6_08 import FULL, GREY, HANDS, SLIP, canvas, crystal, figure, say


@figure("f6-08-mirror-crystals", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Two crystals with a dashed line between them, the mirror. Each is a box that stands upright, and some of its corners are cut off, which gives small coloured faces. In the left crystal the small face of the front is at the left, in the right crystal it is at the right. Each is the mirror image of the other.")
def pair(c):
    canvas(c, FULL, 2.15)
    for x, m, words in ((3.4, -1, "small faces on the left"), (10.0, 1, "small faces on the right")):
        crystal(c, x, 3.15, m, 1.35)
        say(c, x, 0.42, words, color=HANDS[m])
    c.segment((6.7, 0.75), (6.7, 4.8), color=SLIP, width=1.3, dash="dashed")
    say(c, 6.7, 0.42, "mirror", color=SLIP)
    say(c, 6.7, 5.15, "drawn in a simple way", color=GREY)
