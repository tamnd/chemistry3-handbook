"""B2, Chapter 13, one calls a thousand."""

from _b2_13 import DOWN, GATE, UP, page, words

from chb.figlib import FULL, figure

H = 2.3


@figure("b2-13-one-calls-a-thousand", size=(FULL, H), kind="story",
        alt="Four groups of dots from left to right: one, ten, a hundred and a thousand. Arrows between them are marked times 10.")
def f(c):
    page(c, FULL, H)
    for x, n, cols, step, name in ((0.9, 1, 1, 0.3, "1"), (3.5, 10, 2, 0.3, "10"), (6.6, 100, 10, 0.2, "100"), (11.05, 1000, 40, 0.095, "1000")):
        rows = n // cols
        for j in range(n):
            u, v = x + (j % cols - (cols - 1) / 2) * step, 2.9 + (j // cols - (rows - 1) / 2) * step
            c.circle((u, v), 0.36 * step, n=10 if n == 1000 else 24, fill=DOWN if n < 1000 else UP, color=None)
        words(c, x, 0.95, name)
    for a, b in ((1.4, 2.8), (4.15, 5.4), (7.8, 8.95)):
        c.arrow((a, 2.9), (b, 2.9), color=GATE, width=1.8)
        words(c, (a + b) / 2, 3.35, "× 10", GATE)
    for x, t in ((0.9, "start"), (3.5, "stage 1"), (6.6, "stage 2"), (11.05, "stage 3")):
        words(c, x, 0.45, t, "mutedtext")
