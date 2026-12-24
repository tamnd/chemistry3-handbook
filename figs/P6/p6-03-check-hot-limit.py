"""P6, Chapter 3, fig:prt-check-hot. The mean energy of three molecules, to name in the check."""

from _p6_03 import ENERGY, FULL, equal_steps, graph, page, shares_of, words

from chb.figlib import figure


@figure("p6-03-check-hot-limit", size=(FULL, 2.8), kind="graph",
        alt="Three curves A, B and C of the mean energy in steps against kT in steps, from 0 to 4. All three leave "
            "zero together. A bends first and stays below one half. B bends later and stays below one. C goes up "
            "without a bend and leaves the picture at the top.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.4, 1.35, 11.6, 6.0), (0, 4), (0, 2), (0, 1, 2, 3, 4), (0, 0.5, 1, 1.5, 2), "$kT$ in steps",
              "mean energy in steps")
    mean = lambda n: lambda t: sum(e * p for e, p in zip(range(n), shares_of(range(n), t))) if t > 0.03 else 0.0
    ladder = lambda t: equal_steps(1 / t)[1] if t > 0.03 else 0.0
    end = next(t / 1000 for t in range(1000, 4000) if ladder(t / 1000) > 1.97)
    for g, last in ((mean(2), 4), (mean(3), 4), (ladder, end)):
        f.curve(g, 0, last, color=ENERGY, width=1.4, n=300)
    assert abs(mean(2)(1) - 0.269) < 6e-4 and abs(mean(3)(1) - 0.425) < 6e-4 and abs(ladder(1) - 0.582) < 6e-4
    words(c, 11.8, f(0, mean(2)(4))[1], "A", pos="right")
    words(c, 11.8, f(0, mean(3)(4))[1], "B", pos="right")
    words(c, *(f(end, 1.97) + (0.35, -0.1)), "C")
