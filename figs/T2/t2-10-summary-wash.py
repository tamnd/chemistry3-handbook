"""T2, Chapter 10, fig:abx-summary-wash. The chapter in five pictures."""

from _t2 import BACK, GREY, MARK, MOLECULES, STILL, STRUT, WATER, WRONG, page, tint
from _t2_10 import flood, graph, heap, random, rect, shell

from chb.figlib import FULL, figure


@figure("t2-10-summary-wash", size=(FULL, 2.6), kind="drawing",
        alt="Five small pictures in a row. A line above a curve, a line that touches the curve, a tower with a measure beside it, "
            "two films with one of them thick, and a tower full of water with bubbles.")
def views(c):
    page(c, FULL, 2.6)
    rng = random.Random(1)
    X = [1.4 + 2.66 * i for i in range(5)]
    for x, t in zip(X, (["line above", "curve"], ["least", "solvent"], ["chances", r"$\times$ metres"], ["which side", "holds back"], ["the flood"]), strict=True):
        for k, line in enumerate(t):
            c.text((x, 1.15 - 0.42 * k), STRUT + line if not line.startswith("$") else r"\strut " + line)
    for i in (0, 1):
        g = graph(c, (X[i] - 1.0, 2.3, X[i] + 0.9, 5.4), (0, 2), (0, 2.6), [], [], "", "", over=0.1)
        c.path([g(0, 0), g(1.9, 1.2 * 1.9)], color=MOLECULES, width=1.8)
        c.path([g(0, 0.15), g(1.05 if i == 0 else 1.67, 2.0)], color=STILL, width=1.8)
    c.circle(g(1.67, 2.0), 0.1, fill=WRONG, color=WRONG, layer=MARK)
    shell(c, X[2] - 0.7, 2.3, X[2] + 0.4, 5.4)
    heap(c, rng, X[2] - 0.65, 2.55, X[2] + 0.35, 5.2, r=0.22)
    c.arrow((X[2] + 0.7, 2.3), (X[2] + 0.7, 5.4), color="ink", width=0.8, both=True)
    x = X[3]
    rect(c, x - 1.0, 2.3, x - 0.6, 5.4, colour=None, fill=GREY, k=0.8, width=0, layer=BACK)
    rect(c, x - 0.6, 2.3, x + 1.0, 5.4, colour=None, fill=WATER, k=0.75, width=0, layer=BACK)
    c.segment((x - 0.6, 2.3), (x - 0.6, 5.4), color=WATER, width=1.4)
    c.path([(x - 1.0, 5.0), (x - 0.6, 4.85), (x + 1.0, 2.9)], color=MOLECULES, width=1.8)
    x = X[4]
    shell(c, x - 0.6, 2.3, x + 0.6, 5.4, fill=tint(WATER, 0.5))
    heap(c, rng, x - 0.55, 2.55, x + 0.55, 5.2, r=0.22)
    for _ in range(12):
        c.circle((x + rng.uniform(-0.45, 0.45), rng.uniform(2.6, 5.1)), 0.07, color=WATER, width=0.7, fill="#FFFFFF", layer=MARK)
