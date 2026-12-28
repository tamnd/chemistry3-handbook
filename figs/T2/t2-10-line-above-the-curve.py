"""T2, Chapter 10, fig:abx-line-above-the-curve. Distillation, absorption and stripping in one kind of picture."""

from _t2 import MOLECULES, STILL, page, words
from _t2_10 import graph, left

from chb.figlib import FULL, figure

vap = lambda x: 2.5 * x / (1 + 1.5 * x)


@figure("t2-10-line-above-the-curve", size=(FULL, 2.7), kind="graph",
        alt="Three small graphs of the share in the gas against the share in the liquid. In a distillation the operating line lies "
            "below the curve, in an absorption above it, and in a stripping below it. An arrow shows which way the gas changes.")
def views(c):
    page(c, FULL, 2.7)
    kinds = (("distillation", vap, (0.42, (2 * 0.42 + 0.95) / 3), (0.95, 0.95), 0.62, "the vapour gains"),
             ("absorption", lambda x: 0.62 * x, (0.05, 0.13), (0.88, 0.92), 0.50, "the gas loses"),
             ("stripping", lambda x: 0.95 * x, (0.12, 0.03), (0.95, 0.68), 0.58, "the gas gains"))
    for i, (name, f, a, b, at, t) in enumerate(kinds):
        x = 0.9 + 4.25 * i
        g = graph(c, (x, 1.7, x + 3.3, 5.0), (0, 1), (0, 1), [], [], "", "", over=0.15)
        c.path([g(j / 60, f(j / 60)) for j in range(61)], color=MOLECULES, width=1.8)
        c.path([g(*a), g(*b)], color=STILL, width=1.8)
        line = a[1] + (at - a[0]) / (b[0] - a[0]) * (b[1] - a[1])
        c.arrow(g(at, line), g(at, f(at)), color="ink", width=1.4)
        words(c, x + 1.65, 5.95, name)
        words(c, x + 1.65, 0.75, t)
        c.text((x + 3.3, 1.65), "$x$", pos="below", gap=4)
        c.text((x - 0.05, 5.0), "$y$", pos="left", gap=3)
    c.segment((3.2, 0.18), (3.9, 0.18), color=MOLECULES, width=1.8)
    words(c, 4.0, 0.18, "agreement", pos="right", colour=MOLECULES)
    c.segment((7.6, 0.18), (8.3, 0.18), color=STILL, width=1.8)
    words(c, 8.4, 0.18, "operating line", pos="right", colour=STILL)
