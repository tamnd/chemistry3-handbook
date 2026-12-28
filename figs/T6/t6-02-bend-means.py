"""T6, Chapter 2, fig:rfd-bend-means. Two bent lines of Arrhenius, computed. Left: a step with 80 kJ/mol in a row with a step of 10. Right: a way with 30 kJ/mol beside a way with 120."""

import math

from _t6 import A, GREY, MADE, REMOVED, curve, page, plot, says, words
from _t6_02 import GAS

from chb.figlib import FULL, figure


@figure("t6-02-bend-means", size=(FULL, 3.2), kind="graph",
        alt="Two graphs of the logarithm of k against 1000 over T, with warm on the left. In the left one the curve is steep where "
            "it is cold and flat where it is warm. In the right one it is flat where it is cold and steep where it is warm. Dotted "
            "lines show the two single steps.")
def views(c):
    page(c, FULL, 3.2)
    arr = lambda E: lambda u: -E / GAS * (u - 3.0) / 1000
    for k, (x, e1, e2, name, does) in enumerate(((1.3, 80, 10, "steps in a row", "the slower one rules"), (8.0, 30, 120, "ways side by side", "the faster one rules"))):
        at = plot(c, (x, 1.7, x + 4.7, 5.9), (2.6, 3.4), (-4.4, 4.4), (), (), "1000/T", "ln k")
        p, q = arr(e1), arr(e2)
        whole = (lambda u, p=p, q=q: -math.log(math.exp(-p(u)) + math.exp(-q(u)))) if k == 0 else (lambda u, p=p, q=q: math.log(math.exp(p(u)) + math.exp(q(u))))
        for g in (p, q):
            lo = next(i for i in range(801) if g(2.6 + i / 1000) < 4.4)
            hi = max(i for i in range(801) if g(2.6 + i / 1000) > -4.4)
            curve(c, at, g, 2.6 + lo / 1000, 2.6 + hi / 1000, colour=GREY, width=1.0, dash="dotted")
        hi = max(i for i in range(801) if whole(2.6 + i / 1000) > -4.4)
        lo = next(i for i in range(801) if whole(2.6 + i / 1000) < 4.4)
        curve(c, at, whole, 2.6 + lo / 1000, 2.6 + hi / 1000, colour=A, width=2.0)
        words(c, x + 2.9, 7.55, name)
        words(c, x + 2.9, 7.12, does, colour="mutedtext")
        words(c, x + 0.45, 1.3, "warm", colour=MADE)
        words(c, x + 4.3, 1.3, "cold", colour=REMOVED)
    says(c, 13.2, 0.3, "model with two steps in each picture")
