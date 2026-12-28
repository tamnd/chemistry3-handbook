"""B2, Chapter 14, branch by branch."""

from _b2_14 import CARBON, GREY, SWEET, WRONG, page, panel, words

from chb.figlib import FULL, figure

H = 2.8


@figure("b2-14-branch-by-branch", size=(FULL, H), kind="structure",
        alt="Left, a tree of small hexagons: one chain at the bottom carries two, each of these two more, and so on, so that eight chains end at the top with eight red ends. Right, a thread of the same number of units in bends, with one red end.")
def f(c):
    page(c, FULL, H)
    panel(c, 0.15, 0.2, 9.2, 6.9, GREY, k=0.96)
    panel(c, 9.4, 0.2, 13.3, 6.9, GREY, k=0.96)
    r, step = 0.105, 0.23

    def row(p, q, n, end=False):
        for i in range(1, n + 1):
            x, y = p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n
            last = end and i == n
            c.circle((x, y), 0.17 if last else r, fill=WRONG if last else SWEET, color="ink", width=0.7)

    count = 0
    shades = ("tier 1", "tier 2", "tier 3", "tier 4")
    xs = {0: [4.95]}
    for t in range(1, 4):
        w = {1: 2.1, 2: 1.05, 3: 0.52}[t]
        xs[t] = [x + s * w for x in xs[t - 1] for s in (-1, 1)]
    ys = [0.95, 2.05, 3.35, 4.6, 5.9]
    n = 6
    for t in range(4):
        for i, x in enumerate(xs[t]):
            p = (4.95, ys[0]) if t == 0 else (xs[t - 1][i // 2], ys[t])
            q = (x, ys[t + 1])
            c.segment(p, q, color=CARBON, width=1.0)
            row(p, q, n, end=t == 3)
            count += n
        words(c, 0.4, (ys[t] + ys[t + 1]) / 2, shades[t], GREY, pos="right")
    assert count == 90
    words(c, 4.95, 6.45, "8 ends for the enzymes", WRONG)
    words(c, 4.95, 0.52, "90 units")
    line = []
    for j in range(9):
        xr = [9.95 + 0.311 * i for i in range(10)]
        line += [(x, 1.35 + 0.54 * j) for x in (xr if j % 2 == 0 else xr[::-1])]
    assert len(line) == count
    c.path(line, color=CARBON, width=1.0)
    for i, p in enumerate(line):
        c.circle(p, 0.17 if i == 89 else r, fill=WRONG if i == 89 else SWEET, color="ink", width=0.7)
    words(c, 11.35, 6.45, "1 end", WRONG)
    words(c, 11.35, 0.52, "90 units")
