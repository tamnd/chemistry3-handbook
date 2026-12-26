"""S15, Chapter 9, fig:mlr-lab-red-steps. The row of cups of the home lab, with no colours."""

from _s15 import page
from _s15_09 import DOT, cup, hop, words

from chb.figlib import FULL, figure


@figure("s15-09-lab-red-steps", size=(FULL, 1.95), kind="drawing",
        alt="A dish with the red colour, six white cups with the numbers 1 to 6, and apart from them a cup with the letter W. Arrows with the words 1 mL go from the dish to cup 1 and from each cup to the next. "
            "Each of the cups 1 to 6 has 9 mL of water, and W has 10 mL. No colours are shown.")
def f(c):
    page(c, FULL, 1.95)
    step = 1.62
    xs = [1.0 + step * k for k in range(7)]
    c.path([(xs[0] - 0.6, 2.0), (xs[0] - 0.45, 1.6), (xs[0] + 0.45, 1.6), (xs[0] + 0.6, 2.0)], closed=True, width=1.1, fill="white")
    words(c, xs[0], 1.1, ["the red", "colour"])
    for k, x in enumerate(xs):
        if k:
            cup(c, x, 1.6, w=1.2, words_in=str(k), level=0.78)
            words(c, x, 1.1, ["9 mL", "water"])
        if k < 6:
            hop(c, x + 0.2, x + step - 0.2, 3.2, 0.35, "1 mL", DOT)
    x = 12.35
    c.segment((11.52, 0.5), (11.52, 4.2), color="muted", width=0.7, dash="dashed")
    cup(c, x, 1.6, w=1.2, words_in="W", level=0.85)
    words(c, x, 1.1, ["10 mL", "water"])
