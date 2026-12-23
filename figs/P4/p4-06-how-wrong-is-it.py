"""P4, Chapter 6, fig:nev-how-wrong. The error of the short formula for B against the time, for four ratios."""

from _p4_06 import FORWARD, FULL, HIDDEN, USED, FORMED, frame, math, page

from chb.figlib import figure

err = lambda r, x: 100 * ((1 - 1 / r) / (1 - math.exp(-(r - 1) * x)) - 1)   # noqa: E731
assert [round(err(r, 1), 1) for r in (2, 5, 10, 50, 100)] == [-20.9, -18.5, -10.0, -2.0, -1.0]


@figure("p4-06-how-wrong-is-it", size=(FULL, 2.7), kind="graph",
        alt="Error of the short formula for B in percent against the time in units of one over k1, from 0 to 1.5. Four curves come down from above the "
            "picture, pass zero, and settle at minus 20, minus 10, minus 2 and minus 1 percent for the ratios 5, 10, 50 and 100. The larger the "
            "ratio, the earlier and the closer to zero.")
def wrong(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 1.5), (-30, 30), (1.2, 0.6, 11.1, 6.0))
    f.axes("k_1t", "\\text{error of the short formula}", "", "\\%", xticks=(0, 0.5, 1, 1.5), xticklabels=["0", "0.5", "1", "1.5"], yticks=(-20, -10, 0, 10, 20), xat=-30,
           over=0.3)
    for r, col, dash in ((5, FORMED, "solid"), (10, HIDDEN, "solid"), (50, FORWARD, "dashed"), (100, USED, "solid")):
        x0 = -math.log(1 - (1 - 1 / r) / 1.3) / (r - 1)
        f.curve(lambda x, r=r: err(r, x), x0, 1.5, color=col, dash=dash, width=1.1)
        if r > 10:
            c.label(f(0.75, err(r, 0.75)), f"r = {r}", pos="above" if r == 100 else "below", gap=5, color=col)
        else:
            c.label(f(1.5, err(r, 1.5)), f"r = {r}", pos="right", gap=4, color=col)
