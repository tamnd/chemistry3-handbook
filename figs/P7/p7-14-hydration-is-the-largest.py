"""P7, Chapter 14, fig:abs-hydration-is-the-largest. The terms as bars."""

from _p7 import page
from _p7_06 import bar, minus
from _p7_14 import CLUSTER, ION, LEFT, SPLIT, graph, say, tint

from chb.figlib import FULL, MARK, figure

TERMS = (("split", SPLIT), ("tear off", ION), ("into water", CLUSTER), ("what is left", LEFT["cluster"]))
assert round(LEFT["cluster"] / 8) == 52


@figure("p7-14-hydration-is-the-largest", size=(FULL, 2.8), kind="graph",
        alt="Four bars in kilojoules for one mole: split +203.3, tear off the electron +1313.8, into the water -1104.5 with a small mark of 8 to each side, and what is left, 412.5.")
def bars(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 4), (-1500, 1700), (1.8, 0.95, 12.8, 6.3), (), (-1000, -500, 0, 500, 1000, 1500), "", "kJ/mol", yl=["−1,000", "−500", "0", "500", "1,000", "1,500"], grid=False)
    for k, (name, v) in enumerate(TERMS):
        a, b = f(k + 0.28, 0), f(k + 0.72, v)
        last = k == 3
        bar(c, *a, *b, "accent" if last else "ink", tint("accent" if last else "ink", 0.7 if last else 0.85))
        up = v > 0
        say(c, (f(k + 0.5, 0)[0], a[1] + (-0.3 if up else 0.3)), name, pos="center", gap=0)
        say(c, (f(k + 0.5, 0)[0], b[1]), ("+" if up and not last else "") + minus(v), pos="above" if up else "below", gap=2)
    c.segment(f(0, 0), f(4, 0), width=0.9)
    x = f(2.82, 0)[0]
    for s in (-8, 8):
        c.segment((x - 0.1, f(0, CLUSTER + s)[1]), (x + 0.1, f(0, CLUSTER + s)[1]), width=0.7, color="accent", layer=MARK)
    say(c, (x + 0.1, f(0, CLUSTER)[1]), "±8", gap=3, color="accent")
