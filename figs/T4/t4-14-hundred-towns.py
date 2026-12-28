"""T4, Chapter 14, fig:rtk-hundred-towns. A hundred equal towns in one year with 5 cases on average, by chance alone. The moving picture is interactive/rtk-hundred-towns."""

from _t4_14 import BACK, FULL, GREY, MARK, MASS, WRONG, chance, figure, graph, layer, page, rect, says, towns, words


@figure("t4-14-hundred-towns", size=(FULL, 3.0), kind="graph",
        alt="Left, a hundred squares in ten rows, each with the number of cases in one town. Seven squares with 9 or more are red. No plant stands anywhere. Right, bars with the number of towns that have 0, 1, 2 cases and so on up to 12, the highest at 3 to 5.")
def views(c):
    page(c, FULL, 3.0)
    drawn = towns(5, 5)
    for i, k in enumerate(drawn):
        x, y = 0.3 + 0.62 * (i % 10), 6.1 - 0.62 * (i // 10)
        bad = k >= 9
        rect(c, x, y, x + 0.58, y + 0.58, colour=WRONG if bad else GREY, fill=WRONG if bad else MASS, k=0.55 if bad else 0.97 - 0.05 * k, width=1.4 if bad else 0.5, layer=BACK)
        c.text((x + 0.29, y + 0.29), str(k), pos="center", gap=0)
    words(c, 3.4, 7.1, "one square is one town, with its cases")
    f = graph(c, (7.9, 1.25, 13.2, 6.3), (-0.6, 12.6), (0, 21), [0, 3, 6, 9, 12], [0, 5, 10, 15, 20], "cases in one year", "number of towns", high=0.5)
    for k in range(13):
        n = drawn.count(k)
        if n:
            p, q = f(k - 0.4, 0), f(k + 0.4, n)
            rect(c, p[0], p[1], q[0], q[1], colour=WRONG if k >= 9 else MASS, fill=WRONG if k >= 9 else MASS, k=0.55, width=0.8)
        d = f(k, 100 * chance(k, 5))
        c.circle((d[0], d[1]), 0.06, color="ink", width=0.8, fill="#FFFFFF", layer=MARK)
    words(c, 13.3, 5.7, ["dots: the rule", "for chance"], pos="left", colour="mutedtext")
    says(c, 6.5, 0.1, "drawn by a program, by chance only")
