"""O3, Chapter 9, fig:cuh-problem-drift. The ratio of the products in two runs against the part of the product made."""

from _o3_09 import INKS, PA, PB, graph, math, model, page, ratio, run, say, shares

from chb.figlib import FULL, figure

X = (2, 10, 25, 50, 75, 100)
RUNS = ((1, (5.7, 4.7, 3.8, 3.3, 3.2, 3.1)), (2, (5.7, 4.6, 3.2, 2.4, 2.2, 2.1)))


def drift(more, part):
    """The ratio when the part of the product is made: shares 5 to 1, exits 0.02 and 0.60 per minute times more, door 0.50."""
    ka, kb = 0.02 * more, 0.60 * more
    lo, hi = 1e-4, 1e6
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        r = run(0.50, (mid,), bal=0.2, ka=ka, kb=kb)[0]
        lo, hi = (mid, hi) if r[2] + r[3] < part else (lo, mid)
    return r[3] / r[2]


assert all(abs(drift(n, min(x, 99.99) / 100) - y) < 0.06 for n, ys in RUNS for x, y in zip(X, ys, strict=True))


@figure("o3-09-problem-ratio-that-drifts", size=(FULL, 2.6), kind="graph",
        alt="A graph. The ratio P B to P A against the part of the product made so far, from 2 to 100 percent. Run 1 falls from 5.7 over "
            "4.7, 3.8, 3.3 and 3.2 to 3.1. Run 2, with twice the partner, falls from 5.7 over 4.6, 3.2, 2.4 and 2.2 to 2.1.")
def views(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.5, 1.3, 10.2, 5.5), (0, 100), (0, 7), "product made so far, \\%", "ratio " + PB + " : " + PA, (0, 20, 40, 60, 80, 100), range(0, 8))
    for (n, ys), ink, hollow in zip(RUNS, (INKS[0], INKS[1]), (False, True), strict=True):
        for x, y in zip(X, ys, strict=True):
            p = f(x, y)
            r = 0.1 if not hollow else 0.13
            c.circle(tuple(p), r, n=48, fill=None if hollow else ink, color=ink, width=1.3)
        say(c, 10.5, f(0, ys[-1])[1], f"run {n}", pos="right", color=ink)
    say(c, 10.5, f(0, RUNS[1][1][-1])[1] - 0.45, "twice the partner", pos="right", color=INKS[1], size="footnotesize")
    say(c, 10.5, 5.2, "shares A : B = 5 : 1", pos="right")
    model(c, 13.3, 0.25)
