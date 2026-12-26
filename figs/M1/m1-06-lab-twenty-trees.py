"""M1, Chapter 6, fig:gel-lab-twenty-trees. Twenty trees with each chance."""

from _m1_06 import FILL, ONE, TWO, graph, page, tint, words

from chb.figlib import FULL, figure


@figure("m1-06-lab-twenty-trees", size=(FULL, 2.7), kind="graph",
        alt="Two graphs with bars for the generations 1 to 4. Left, p = 0.3: 20, 17, 10 and 7 dots, near the marks of the count at 20, 18, 10.8 and 6.5. Right, p = 0.7: 20, 42, 57 and 77 dots, near the marks at 20, 42, 58.8 and 82.3.")
def lab_twenty_trees(c):
    page(c, FULL, 2.7)
    for x, p, seen in ((1.2, 0.3, (20, 17, 10, 7)), (7.8, 0.7, (20, 42, 57, 77))):
        f = graph(c, (0.4, 4.6), (0, 90), (x, 1.25, x + 5.2, 5.9), range(1, 5), range(0, 91, 30), "generation", "dots in 20 trees")
        for g, n in enumerate(seen, start=1):
            a, b = f(g - 0.28, 0), f(g + 0.28, n)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(ONE, 0.45), color=None, layer=FILL)
            want = 20 if g == 1 else 20 * 3 * p * (2 * p) ** (g - 2)
            c.segment(f(g - 0.36, want), f(g + 0.36, want), color=TWO, width=2.6)
            words(c, f(g, 0)[0], f(0, max(n, want))[1] + 0.27, str(n), ONE)
        c.label((x + 0.75, 5.45), rf"p = {p}", pos="center")
