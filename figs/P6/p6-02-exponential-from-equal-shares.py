"""P6, Chapter 2, fig:bol-exponential. What is left when one price is paid in 2 to 100 pieces."""

from _p6_02 import FACTOR, FULL, MANY, MARK, SMALL, exp, page, pl, words

from chb.figlib import figure


@figure("p6-02-exponential-from-equal-shares", size=(FULL, 2.9), kind="graph",
        alt="Four stairs that fall from 1 beside a smooth curve. In two pieces 0.25 is left at the end, in four "
            "0.316, in ten 0.349, in a hundred 0.366. The smooth curve ends at 0.368.")
def f(c):
    page(c, FULL, 2.9)
    told = {2: 0.250, 4: 0.316, 10: 0.349, 100: 0.366}
    assert round(exp(-1), 3) == 0.368
    for i, n in enumerate(told):
        assert abs((1 - 1 / n) ** n - told[n]) < 0.0006
        f = pl.Frame(c, (0, 1), (0, 1), box=(0.75 + 3.3 * i, 1.35, 3.25 + 3.3 * i, 5.7))
        f.axes("", "", xticks=(0, 1), yticks=(0, 0.5, 1) if i == 0 else (), over=0.12, grid=False)
        pts = [(0, 1.0)]
        for j in range(1, n + 1):
            pts += [(j / n, pts[-1][1]), (j / n, (1 - 1 / n) ** j)]
        c.path([f(*p) for p in pts], color=MANY, width=1.2)
        f.curve(lambda x: exp(-x), 0, 1, color=FACTOR, width=1.4, dash="dashed")
        c.circle(f(1, told[n]), 0.08, color=MANY, width=0.6, fill=MANY, layer=MARK)
        words(c, 2.05 + 3.3 * i, 6.15, f"{n} pieces")
        words(c, 2.35 + 3.3 * i, 1.35 + 4.35 * told[n] - 0.42, f"{told[n]:.3f}", size=SMALL, color=MANY)
    words(c, 6.7, 0.4, "part of the price that is paid")
    words(c, 0.3, 6.75, "ways that are left", pos="right")
