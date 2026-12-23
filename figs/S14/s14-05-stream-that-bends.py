"""S14, Chapter 5, fig:une-stream-that-bends. A stream from a cup, without and with a rubbed balloon beside it."""

from _s14_05 import balloon, cup, page, rule, stream, tub, words
from chb.figlib import FULL, figure


@figure("s14-05-stream-that-bends", size=(FULL, 2.9), kind="drawing",
        alt="Two pictures side by side. Left, a thin stream falls straight down from a hole in the bottom of a paper cup into a tub. Right, the same "
            "cup, and a red balloon stands beside the stream. The stream leaves its line and curves toward the balloon.")
def bends(c):
    page(c, FULL, 2.9)
    for x, bend in ((3.4, 0.0), (9.4, 0.95)):
        cup(c, x, 5.2)
        tub(c, x + bend * 0.8, 0.75)
        if bend:
            c.segment((x, 5.1), (x, 1.75), color="muted", width=0.7, dash="dashed")
            balloon(c, x + 2.0, 3.35, 1.0, knot=0)
        stream(c, x, 5.2, 1.05, bend, start=4.7)
    words(c, (3.4, 0.35), "nothing is near", size="footnotesize")
    words(c, (10.2, 0.35), "a rubbed balloon is near", size="footnotesize")
    rule(c, 6.5, 0.4, 7.0)
