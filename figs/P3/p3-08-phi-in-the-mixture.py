"""P3, Chapter 8, fig:fug-phi-mixture. phi of ammonia at 723 K, pure and among nitrogen and hydrogen, by Peng and Robinson."""

from _p3_08 import COL, WORK, blend, dot, line, page, phi, physics, words

from chb.figlib import FULL, figure

T = 723.15
X = {"NH3": 0.169, "N2": 0.831 / 4, "H2": 0.831 * 3 / 4}


@figure("p3-08-phi-in-the-mixture", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="phi of ammonia from 0 to 1000 bar. Pure, it falls to 0.91 near 600 bar and comes back to 0.94. In the mixture it stays between 0.99 and 1.00 up to 380 bar and climbs to 1.09. "
            "At 100 bar the two points are at 0.971 and 0.994.")
def two(c):
    page(c, FULL, 2.9)
    f = physics.Frame(c, (0, 1000), (0.88, 1.12), box=(1.2, 1.1, 10.6, 6.4))
    f.axes("", "", "", "", xticks=(0, 200, 400, 600, 800, 1000), yticks=(0.9, 0.95, 1.0, 1.05, 1.1), yticklabels=["0.90", "0.95", "1.00", "1.05", "1.10"])
    c.segment(tuple(f(0, 1)), tuple(f(1000, 1)), color="ink", width=1.0, dash="dashed")
    ps = [1 + 999 * k / 100 for k in range(101)]
    one = [(p, phi("NH3", T, p)) for p in ps]
    mix = [(p, blend(X, T, p)[1]["NH3"]) for p in ps]
    line(c, f, one, COL["NH3"], 2.0)
    line(c, f, mix, WORK, 2.0)
    a, b = phi("NH3", T, 100), blend(X, T, 100)[1]["NH3"]
    assert (round(a, 3), round(b, 3), round(min(q for _, q in one), 2), round(one[-1][1], 2), round(mix[-1][1], 2)) == (0.971, 0.994, 0.91, 0.94, 1.09)
    assert all(0.99 < q < 1.0005 for p, q in mix if p < 380), mix
    dot(c, f(100, a), COL["NH3"], 0.1)
    dot(c, f(100, b), WORK, 0.1)
    words(c, 10.75, f(0, one[-1][1])[1], "pure ammonia", COL["NH3"], pos="right")
    words(c, 10.75, f(0, mix[-1][1])[1], "in the mixture", WORK, pos="right")
    words(c, 0.1, 6.9, r"$\phi$ \strut of ammonia", "mutedtext", pos="right")
    words(c, 5.9, 0.35, "pressure in bar")
