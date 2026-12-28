"""E3, Chapter 9, fig:nos-chance. How often forty people who guess get each number of right answers."""

from _e3_09 import FULL, GREY, HOT, figure, graph, math, page, tint, words

N, P = 40, 1 / 3
CHANCE = [math.comb(N, k) * P ** k * (1 - P) ** (N - k) for k in range(N + 1)]


@figure("e3-09-lab-chance-or-not", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars for 0 to 28 right answers. The highest bar, 13 percent, is at 13. The bars from 20 on are dark, and together they make 2.1 "
            "percent.")
def chance(c):
    page(c, FULL, 2.7)
    tail = sum(CHANCE[20:])
    assert round(100 * tail, 1) == 2.1 and max(range(N + 1), key=CHANCE.__getitem__) == 13
    f = graph(c, (1, 28), (0, 15), (1.3, 1.25, 13.1, 6.1), [5, 10, 15, 20, 25], [0, 5, 10, 15], "right answers of 40", r"how often, in \%")
    for k in range(2, 28):
        a, b = f.P((k - 0.38, 0)), f.P((k + 0.38, 100 * CHANCE[k]))
        dark = k >= 20
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=HOT if dark else tint(GREY, 0.6), color=HOT if dark else GREY, width=0.8)
    words(c, *f.P((23.2, 5.0)), r"20 or more: 2.1 \%", color=HOT)
    words(c, *f.P((22.0, 11.6)), "one chance in three", color="mutedtext")
