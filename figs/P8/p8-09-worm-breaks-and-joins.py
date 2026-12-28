"""P8, Chapter 9: a stretched net of worms forgets the pull."""

from _p8_09 import FULL, HEAD, REPEL, figure, page, panel, pool, smooth, words, worm


@figure("p8-09-worm-breaks-and-joins", size=(FULL, 2.45), kind="drawing",
        alt="Three moments. First two worms are stretched between the left and the right side, with arrows that pull. Then the upper worm has broken in "
            "the middle, and one new end lies near the lower worm. Last the pieces have joined in a new way, the worms are bent again, "
            "and the arrows are gone.")
def joins(c):
    page(c, FULL, 2.45)
    for k, (t, s) in enumerate((("a jerk", "all are stretched"), ("a worm breaks", "two new ends"), ("they join again", "the pull is gone"))):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.15, x + 4.25, 6.05, t)
        pool(c, x + 0.1, 0.95, x + 4.15, 5.45, skin=False, light=0.86)
        words(c, x + 2.12, 0.55, s, colour="mutedtext")
        l, r = x + 0.75, x + 3.5
        if k == 0:
            worm(c, smooth([(l, 4.4), (x + 1.7, 4.2), (x + 2.6, 4.05), (r, 4.3)]), 0.26)
            worm(c, smooth([(l, 2.3), (x + 1.5, 2.75), (x + 2.7, 2.9), (r, 2.4)]), 0.26)
            worm(c, smooth([(x + 1.0, 1.4), (x + 1.55, 2.4), (x + 2.1, 3.9), (x + 2.75, 4.95)]), 0.26)
            for y in (4.4, 2.35):
                c.path([(l - 0.12, y), (l - 0.55, y)], arrow="->", color=REPEL, width=1.8)
                c.path([(r + 0.12, y), (r + 0.55, y)], arrow="->", color=REPEL, width=1.8)
        elif k == 1:
            worm(c, smooth([(l, 4.4), (x + 1.1, 4.5), (x + 1.55, 4.25)]), 0.26)
            worm(c, smooth([(x + 2.65, 3.75), (x + 3.0, 4.25), (r, 4.3)]), 0.26)
            worm(c, smooth([(l, 2.3), (x + 1.5, 2.75), (x + 2.7, 2.9), (r, 2.4)]), 0.26)
            worm(c, smooth([(x + 1.0, 1.4), (x + 1.55, 2.4), (x + 2.1, 3.9), (x + 2.75, 4.95)]), 0.26)
            c.circle((x + 1.55, 4.25), 0.3, color=HEAD, width=1.0, dash="dashed")
            c.circle((x + 2.65, 3.75), 0.3, color=HEAD, width=1.0, dash="dashed")
        else:
            worm(c, smooth([(l, 4.4), (x + 1.0, 4.85), (x + 1.45, 4.35), (x + 1.75, 4.75), (x + 2.35, 4.6), (x + 2.75, 4.95)]), 0.26)
            worm(c, smooth([(l, 2.3), (x + 1.2, 2.9), (x + 1.6, 2.3), (x + 2.15, 2.8), (x + 2.4, 3.5), (x + 3.0, 4.15), (r, 4.3)]), 0.26)
            worm(c, smooth([(x + 1.0, 1.4), (x + 1.7, 1.5), (x + 2.2, 2.0), (x + 2.8, 1.7), (x + 3.1, 2.4), (r, 2.4)]), 0.26)
