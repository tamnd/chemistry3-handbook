"""E1, Chapter 12, fig:pil-share-or-amount. Eight portions lost by a share in each hour, and by an amount in each hour."""

from _e1 import page
from _e1_12 import ACTIVE, STRUT, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BLUE = "#1D4ED8"
SHARE = [8 * 0.5 ** k for k in range(5)]
AMOUNT = [max(0, 8 - 4 * k) for k in range(5)]
assert SHARE[0] - SHARE[1] == AMOUNT[0] - AMOUNT[1] == 4


@figure("e1-12-share-or-amount", size=(FULL, 2.3), kind="graph",
        alt="Two graphs with the same axes, portions from 0 to 8 against hours from 0 to 4. Left: a curve through 8, 4, 2, 1 and 0.5, which loses 4, 2 and 1. Right: a straight line from 8 "
            "through 4 to 0 after two hours, which loses 4 and 4.")
def two(c):
    page(c, FULL, 2.3)
    for k, (x, ys, t, col) in enumerate(((0.75, SHARE, "a share in each hour", ACTIVE), (7.75, AMOUNT, "an amount in each hour", BLUE))):
        f = ph.Frame(c, (0, 4), (0, 8), box=(x, 1.0, x + 5.0, 4.75))
        f.axes("", "", "", "", xticks=range(5), yticks=(0, 2, 4, 6, 8), over=(0.2, 0.15))
        words(c, x + 3.1, 5.35, t, color=col)
        if k == 0:
            c.path(f.fn(lambda u: 8 * 0.5 ** u, 0, 4), color=col, width=1.8)
        else:
            c.path(f.pts([0, 2, 4], [8, 0, 0]), color=col, width=1.8)
        for i in range(3 if k == 0 else 2):
            a, b = f(i + 0.0, ys[i]), f(i + 0.0, ys[i + 1])
            q = f(i + 1, ys[i])
            c.path([a, q], color="muted", width=0.6, dash="dashed")
            c.arrow(q, f(i + 1, ys[i + 1]), color="ink", width=1.0)
            c.text((q[0], (a[1] + b[1]) / 2), STRUT + f"{ys[i] - ys[i + 1]:g}", pos="right", halo=True, gap=3)
        c.text((x + 5.2, 0.3), "hours", pos="left", gap=0)
        if not k:
            c.text((0.05, 5.4), "portions", pos="right", gap=0)
