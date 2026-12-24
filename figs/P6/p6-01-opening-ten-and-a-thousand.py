"""P6, Chapter 1, fig:thr-opening. Three throws of ten squares and three throws of a thousand, by a program with a fixed seed."""

from _p6_01 import FILL, FULL, GREY, WAY, page, random, rect, square, words

from chb.figlib import figure

SEED = 4                    # the throws of the text


@figure("p6-01-opening-ten-and-a-thousand", size=(FULL, 2.95), kind="drawing",
        alt="Two rows with three throws each. In the upper row ten squares fell and show 7, 5 and 3 dots. In the "
            "lower row a thousand small squares fell and show 495, 482 and 504 dots, and the three pictures look "
            "alike.")
def f(c):
    page(c, FULL, 2.95)
    rnd = random.Random(SEED)
    small = [[rnd.random() < 0.5 for _ in range(10)] for _ in range(3)]
    large = [[rnd.random() < 0.5 for _ in range(1000)] for _ in range(3)]
    assert [sum(s) for s in small] == [7, 5, 3] and [sum(s) for s in large] == [495, 482, 504]
    words(c, 0, 7.2, "Ten squares", pos="right", color=GREY)
    words(c, 0, 4.0, "A thousand squares", pos="right", color=GREY)
    for i in range(3):
        x0 = 0.15 + 4.5 * i
        for j, up in enumerate(small[i]):
            square(c, x0 + 0.8 * (j % 5) + 0.18, 6.2 - 0.62 * (j // 5), up)
        words(c, x0 + 2.0, 5.1, f"{sum(small[i])} dots", color=WAY)
        a, y0 = 0.1, 1.0                                   # fifty squares in a row, twenty rows, neighbours joined
        rect(c, x0, y0, x0 + 40 * a, y0 + 25 * a, color=GREY, width=0.5)
        for row in range(25):
            line = large[i][40 * row:40 * row + 40] + [False]
            start = None
            for k, up in enumerate(line):
                if up and start is None:
                    start = k
                if not up and start is not None:
                    rect(c, x0 + start * a, y0 + row * a, x0 + k * a, y0 + (row + 1) * a, color=None, fill=WAY, k=0.25, layer=FILL)
                    start = None
        words(c, x0 + 2.0, 0.55, f"{sum(large[i])} dots", color=WAY)
