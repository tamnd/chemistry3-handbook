"""P3, Chapter 5, fig:low-stillness. The levels of one shaking atom, warm and at zero."""

from _p3_05 import ENTROPY, HEAT, WORK, curve, dot, page, tint, words

from chb.figlib import WIDE, figure


@figure("p3-05-misconception-zero-is-stillness", size=(WIDE, 2.75), aspect="auto", kind="graph",
        alt="Two bowls with the same five levels at equal distances. In the warm bowl there are dots on four levels, most on the lowest. In the bowl at zero all dots lie on the lowest level, which is half a step above the bottom.")
def bowls(c):
    page(c, WIDE, 2.75)
    step = 0.95
    for x0, name, col, counts in ((2.75, "warm", HEAT, (6, 3, 2, 1, 0)), (8.1, "at 0 K", WORK, (12, 0, 0, 0, 0))):
        assert sum(counts) == 12
        bowl = [(x0 + u, 0.75 + 1.02 * u * u) for u, _ in curve(lambda u: u, -2.22, 2.22, 90)]
        c.path([*bowl], closed=True, fill=tint(col, 0.93), color=None)
        c.path(bowl, color="ink", width=1.6)
        for n, k in enumerate(counts):
            y = 0.75 + step * (n + 0.5)
            half = ((y - 0.75) / 1.02) ** 0.5
            c.segment((x0 - half, y), (x0 + half, y), color=col if k else "muted", width=1.8 if k else 0.9)
            for i in range(k):
                row, inrow = divmod(i, 6)
                m = min(6, k - 6 * row)
                dot(c, (x0 + 0.21 * (inrow - (m - 1) / 2), y + 0.12 + 0.2 * row), col, 0.08)
        words(c, x0, 6.45, name, col)
    c.arrow((9.55, 0.75), (9.55, 0.75 + step / 2), color=ENTROPY, width=1.3, both=True)
    c.segment((8.1, 0.75), (9.8, 0.75), color=ENTROPY, width=0.8, dash="dotted")
    c.segment((8.75, 0.75 + step / 2), (9.8, 0.75 + step / 2), color=ENTROPY, width=0.8, dash="dotted")
    words(c, 8.1, 0.3, "half a step stays", ENTROPY)
