"""T2, Chapter 1, fig:stw-spoon-folds. A dark drop in a square of clear syrup, and the bands after each time that it is drawn out and folded."""

from _t2 import GREY, SUGAR, words
from _t2_01 import BACK, math, page, rect

from chb.figlib import FULL, figure

SHARE = 0.4


@figure("t2-01-spoon-folds", size=(FULL, 2.3), kind="drawing",
        alt="Six squares. In the first there is a round dark drop. Then one dark band, two, four, eight and sixteen thinner bands. "
            "The dark area is the same in each square.")
def views(c):
    page(c, FULL, 2.3)
    s = 1.86
    for i, n in enumerate((0, 1, 2, 4, 8, 16)):
        x, y = 0.55 + 2.1 * i, 1.7
        rect(c, x, y, x + s, y + s, colour="ink", fill=SUGAR, k=0.93, width=0.9, layer=BACK)
        if n == 0:
            c.circle((x + s / 2, y + s / 2), s * math.sqrt(SHARE / math.pi), fill=SUGAR, color=SUGAR, width=0.4)
        for k in range(n):
            a = y + s * (k + 0.5 - SHARE / 2) / n
            rect(c, x, a, x + s, a + s * SHARE / n, colour=None, fill=SUGAR, k=0.0, width=0)
        words(c, x + s / 2, 1.2, "a drop" if n == 0 else "1 band" if n == 1 else f"{n} bands")
        if i:
            c.arrow((x - 1.0, 4.35), (x + 0.45, 4.35), color=GREY, width=1.0)
    words(c, 6.73, 4.85, "draw it out and fold it, again and again", colour="mutedtext")
    words(c, 6.73, 0.55, "the dark area is always the same")
