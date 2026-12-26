"""P6, Chapter 7, fig:keq-heat-iodine. Fifty iodine molecules at three temperatures and 0.1 bar. The still picture of
interactive/heat-the-iodine."""

from _p6_07 import ENERGY, FULL, MANY, MARK, SMALL, WAY, cos, page, pi, random, rect, sin, split, tint, words

from chb.figlib import figure

FRAMES = ((1000, 4), (1200, 19), (1400, 39))


@figure("p6-07-heat-the-iodine", size=(FULL, 2.45), kind="drawing",
        alt="Three boxes with fifty iodine molecules each at the start, at 0.1 bar. At 1000 kelvin 4 of them are split, at 1200 kelvin 19, and at "
            "1400 kelvin 39. Each split molecule is two single atoms in brown.")
def f(c):
    page(c, FULL, 2.45)
    for i, (t, n) in enumerate(FRAMES):
        assert round(50 * split(t, 0.1)) == n
        x0, y0, rnd = 0.3 + 4.5 * i, 1.0, random.Random(7)
        first = list(range(50))
        rnd.shuffle(first)
        rect(c, x0 - 0.1, y0 - 0.1, x0 + 3.95, y0 + 4.2, width=1.2)
        for m in range(50):
            x, y = x0 + 0.77 * (m % 5) + 0.385, y0 + 0.41 * (m // 5) + 0.205
            a, b = rnd.uniform(-0.06, 0.06), rnd.uniform(-0.06, 0.06)
            if first.index(m) < n:
                dx, dy, color, k = 0.19, b, MANY, 0.3
            else:
                turn = rnd.uniform(0, pi)
                dx, dy, color, k = 0.08 * cos(turn), 0.08 * sin(turn), WAY, 0.85
            for u in (-1, 1):
                c.circle((x + a + u * dx, y + 0.4 * b + u * dy), 0.095, color=color, width=0.8, fill=tint(color, k), layer=MARK)
        words(c, x0 + 1.92, 5.7, f"{t} K", color=ENERGY)
        words(c, x0 + 1.92, 0.4, f"{n} of 50 split", size=SMALL, color=MANY)
