"""O1, Chapter 11, fig:cjg-error-final. One flask at two times: twenty molecules each."""

import random

from _o1_11 import FAR, NEAR, page, way, words

from chb.figlib import FULL, figure

H = 2.3


def flask(c, x, y, near, seed):
    """A round flask with twenty molecules; near of them are the near product, drawn as squares."""
    c.circle((x, y), 1.45, color="ink", width=1.1)
    c.path([(x - 0.4, y + 2.1), (x - 0.4, y + 1.39)], color="ink", width=1.1)
    c.path([(x + 0.4, y + 2.1), (x + 0.4, y + 1.39)], color="ink", width=1.1)
    spots = [(x + 0.48 * i, y + 0.48 * j) for i in range(-2, 3) for j in range(-2, 3) if abs(i) + abs(j) < 4][:21]
    spots.remove((x, y))
    random.Random(seed).shuffle(spots)
    assert len(spots) == 20
    for k, (a, b) in enumerate(spots):
        if k < near:
            c.rounded_rect(a - 0.13, b - 0.13, a + 0.13, b + 0.13, 0.02, fill=NEAR, color=None)
        else:
            c.circle((a, b), 0.15, fill=FAR, color=None)


@figure("o1-11-error-fast-is-final", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two round flasks with twenty molecules each. The first, soon after the start in ice: fourteen blue squares and six orange balls. The second, after it "
            "stood at 40 degrees: three blue squares and seventeen orange balls.")
def final(c):
    page(c, FULL, H)
    flask(c, 2.6, 2.75, 14, 3)
    flask(c, 8.0, 2.75, 3, 4)
    way(c, 4.4, 2.75, 1.8, "warmed", "to 40 °C")
    words(c, 2.6, 0.75, "first, in ice")
    words(c, 8.0, 0.75, "later, at rest")
    c.rounded_rect(10.4, 3.27, 10.66, 3.53, 0.02, fill=NEAR, color=None)
    c.circle((10.53, 2.6), 0.15, fill=FAR, color=None)
    words(c, 10.85, 3.4, "near product", NEAR, "right")
    words(c, 10.85, 2.6, "far product", FAR, "right")
