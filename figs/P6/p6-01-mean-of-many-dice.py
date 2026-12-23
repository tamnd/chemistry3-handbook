"""P6, Chapter 1, fig:thr-mean-of-many-dice. The chance of each mean value for 1, 2, 10 and 100 dice, by counting in full."""

from _p6_01 import FACTOR, FILL, FULL, MANY, SMALL, dice_sums, page, pl, rect, sqrt, words

from chb.figlib import figure


@figure("p6-01-mean-of-many-dice", size=(FULL, 2.3), kind="graph",
        alt="Four graphs of the chance over the mean of the dice from 1 to 6. One die gives six equal bars, two "
            "dice a roof, ten dice a hill, and a hundred dice a narrow hill at 3.5. The spread is 49, 35, 15 and "
            "4.9 percent of the mean.")
def f(c):
    page(c, FULL, 2.3)
    for i, n in enumerate((1, 2, 10, 100)):
        p = dice_sums(n)
        m = [(n + j) / n for j in range(len(p))]
        mean = sum(a * b for a, b in zip(m, p))
        s = 100 * sqrt(sum((a - mean) ** 2 * b for a, b in zip(m, p))) / mean
        want = {1: "49", 2: "35", 10: "15", 100: "4.9"}[n]
        assert f"{s:.{1 if n == 100 else 0}f}" == want and abs(mean - 3.5) < 1e-9
        top = 1.3 * max(p)
        f = pl.Frame(c, (0.4, 6.6), (0, top), box=(0.25 + 3.4 * i, 1.35, 3.05 + 3.4 * i, 4.6))
        c.segment(f(0.4, 0), f(6.7, 0), width=0.9)
        for t in range(1, 7):
            c.tick(f(t, 0), (0, 1))
            c.text(f(t, 0), f"{t}", pos="below", size=SMALL, tick=True, gap=2.6)
        w = 0.8 / n if n < 10 else 1 / n
        for x, h in zip(m, p):
            if h > top / 500:
                (a, b), (d, e) = f(x - w / 2, 0), f(x + w / 2, h)
                rect(c, a, b, d, e, color=None, fill=MANY, k=0.25, layer=FILL)
        words(c, 1.65 + 3.4 * i, 5.4, f"{n} dice" if n > 1 else "1 die")
        words(c, 1.65 + 3.4 * i, 4.5, f"spread {want} \\%", color=FACTOR)
    words(c, 6.7, 0.35, "mean of all dice")
