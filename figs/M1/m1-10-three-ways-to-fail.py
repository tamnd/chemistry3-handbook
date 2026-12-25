"""M1, Chapter 10: three ways to fail."""

import math

from _m1_10 import RADICAL, graph, page, words

from chb.figlib import FULL, figure


H = 3.45


@figure("m1-10-three-ways-to-fail", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three columns with two graphs each. Death: the logarithm bends down below the grey line, the length stays on it. Transfer: the logarithm stays "
            "on the line, the length bends down. Slow start: the logarithm begins flat and then runs beside the line, the length lies above the line at first and comes back to it.")
def three_ways(c):
    page(c, FULL, H)
    late = [(t, t - (1 - math.exp(-t)), 1 - math.exp(-t)) for t in (0.02 * k for k in range(1, 226))]
    cases = (("death", lambda t: (1 - math.exp(-0.6 * t)) / 0.6, None), ("transfer", None, lambda x: 100 * x / (1 + x)), ("slow start", "late", "late"))
    for k, (what, a, b) in enumerate(cases):
        x0 = 1.05 + 4.45 * k
        f = graph(c, (0, 3), (0, 3), (x0, 5.0, x0 + 3.05, 7.6), (0, 1, 2, 3), (0, 1, 2, 3), "time" if k == 1 else "", r"$\ln([\mathrm{M}]_0/[\mathrm{M}])$" if k == 0 else "", up=0.22, down=0.72)
        g = graph(c, (0, 1), (0, 100), (x0, 1.15, x0 + 3.05, 3.6), (0, 0.5, 1), (0, 50, 100), "conversion" if k == 1 else "", "mean length" if k == 0 else "", up=0.2, down=0.72)
        words(c, x0 + 1.55, 8.4, what)
        f.curve(lambda t: t, 0, 3, color="muted", width=1.1, n=2)
        g.curve(lambda x: 100 * x, 0, 1, color="muted", width=1.1, n=2)
        if a == "late":
            c.path([f(t, y) for t, y, _ in late if t <= 3], color=RADICAL, width=1.8)
            c.path([g(1 - math.exp(-y), 100 * (1 - math.exp(-y)) / s) for _, y, s in late], color=RADICAL, width=1.8)
        else:
            f.curve(a or (lambda t: t), 0, 3, color=RADICAL, width=1.8, n=60)
            g.curve(b or (lambda x: 100 * x), 0, 1, color=RADICAL, width=1.8, n=60)
