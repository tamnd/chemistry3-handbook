"""P6, Chapter 11, fig:rdf-lab-result. The result of ten beads in each of five trays, and the mean (simulated)."""

from _p6_11 import ENERGY, GREY, MARK, NARROW, TEN, TRAYS, WAY, by_chance, graph, inner, one, page, random, ratios, rings, words

from chb.figlib import figure


@figure("p6-11-lab-result", size=(NARROW, 2.5), kind="graph",
        alt="Five columns of open rings over a line. The line goes 1.70, 1.12, 0.80, 1.06, 1.12. Around the first point the "
            "rings spread from 1.4 to 2.0, and around the others about as much.")
def fig(c):
    page(c, NARROW, 2.5)
    f = graph(c, (1.2, 1.35, 9.0, 5.5), (5, 17), (0, 2.6), (6, 8, 10, 12, 14, 16), (0, 1, 2), "distance / mm", "ratio")
    one(c, f, "")
    all_, n = [0] * 5, 0
    for t in range(1, 6):
        p = TRAYS[f"walls-{t}"]
        some = inner(p)
        n += len(some)
        all_ = [a + sum(rings(p, i, n=5)[k] for i in some) for k, a in enumerate(all_)]
        ten = TEN if t == 5 else random.Random(t).sample(some, 10)
        v = ratios(p, ten, n=5)
        print(t, [round(x, 2) for x in v])
        for j, x in enumerate(v):
            c.circle(f(7 + 2 * j + 0.22 * (t - 3), x), 0.09, color=ENERGY if t == 5 else GREY, width=1.1, layer=MARK)
    mean = [a / n / e for a, e in zip(all_, by_chance(n=5))]
    assert n == 448 and [round(x, 2) for x in mean] == [1.70, 1.12, 0.80, 1.06, 1.12] or print(n, mean)
    c.path([f(7 + 2 * j, x) for j, x in enumerate(mean)], color=WAY, width=1.8)
    words(c, 9.2, f(0, 1.12)[1] + 0.25, "448 beads", pos="right", color=WAY)
    c.circle((9.35, 4.7), 0.09, color=ENERGY, width=1.1)
    words(c, 9.6, 4.7, "the paper way", pos="right", color=ENERGY)
    c.circle((9.35, 4.15), 0.09, color=GREY, width=1.1)
    words(c, 9.6, 4.15, "other trays", pos="right", color=GREY)
