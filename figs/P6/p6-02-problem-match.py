"""P6, Chapter 2, fig:bol-problem-match. Three samples and their three curves in another order."""

from _p6_02 import FACTOR, FULL, levels, page, pl, rounded, shares, words

from chb.figlib import figure


@figure("p6-02-problem-match", size=(FULL, 2.8), kind="graph",
        alt="On the left three ladders with twenty molecules each. Sample 1 has 12, 5, 2 and 1 on its lowest "
            "levels. Sample 2 has 17 and 3. Sample 3 has 7, 5, 3, 2, 2 and 1. On the right three falling curves a, "
            "b and c. Curve a falls slowest and curve c falls fastest.")
def f(c):
    page(c, FULL, 2.8)
    lad = ((1, 0.37), (2, 0.14), (3, 0.72))
    for i, (s, x) in enumerate(lad):
        n = rounded([20 * v for v in shares(range(6), x)], 20)
        assert [v for v in n if v] == [[12, 5, 2, 1], [17, 3], [7, 5, 3, 2, 2, 1]][i], n
        levels(c, 0.4 + 2.35 * i, 2.35 + 2.35 * i, 1.4, 0.82, range(6), n, r=0.055)
        words(c, 1.37 + 2.35 * i, 0.55, f"sample {s}")
    f = pl.Frame(c, (0, 5), (0, 1), box=(8.4, 1.4, 12.6, 5.8))
    f.axes("", "", xticks=range(6), yticks=(0, 0.5, 1), over=0.2)
    for (s, x), dash, letter, at in ((lad[2], "solid", "a", 3.0), (lad[0], "dashed", "b", 1.35), (lad[1], "dotted", "c", 0.55)):
        f.curve(lambda e, x=x: x**e, 0, 5, color=FACTOR, width=1.5, dash=dash)
        q = f(at, x**at)
        words(c, q[0] + (0.3 if letter != "c" else -0.2), q[1] + (0.25 if letter != "c" else -0.22), letter, color=FACTOR)
    words(c, 10.5, 0.55, "level")
    words(c, 7.5, 6.45, "share of the lowest level", pos="right")
