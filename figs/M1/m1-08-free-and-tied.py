"""M1, Chapter 8, fig:cei-free-and-tied. Forty free molecules and the same forty as units of one chain."""

from _m1_08 import FULL, W, chain, figure, free, math, page, panel, spots, walk, words

LINE = walk(40, (0, 0), 0.27, 62, seed=22)


@figure("m1-08-free-and-tied", size=(FULL, 2.2), kind="particles",
        alt="Two square frames. Left: 40 separate balls, spread by chance, some with small arrows. Right: 40 balls tied in one bent chain.")
def f(c):
    page(c, FULL, 2.2)
    m = W / 2
    for k, t in enumerate(("40 free molecules", "40 units of one chain")):
        panel(c, k * m + 0.3, 0.75, (k + 1) * m - 0.3, 5.45, k=0.97)
        words(c, (k + 0.5) * m, 0.35, t)
    for k, p in enumerate(spots(40, (0.65, 1.1, m - 0.65, 5.1), 3, 0.5)):
        a = 2.4 * k
        if k % 3 == 0:
            q = (p[0] + 0.36 * math.cos(a), p[1] + 0.36 * math.sin(a))
            c.arrow(p, q, color="muted", width=0.8)
        free(c, p, 0.12)
    xs, ys = [p[0] for p in LINE], [p[1] for p in LINE]
    dx, dy = 1.5 * m - (min(xs) + max(xs)) / 2, 3.1 - (min(ys) + max(ys)) / 2
    assert max(xs) - min(xs) < 5.4 and max(ys) - min(ys) < 4.2
    chain(c, [(x + dx, y + dy) for x, y in LINE], r=0.12)
