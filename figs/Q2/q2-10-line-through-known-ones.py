"""Q2, Chapter 10, fig:irn-known-line. The thirteen measured shifts over the shieldings, the best line, and what is left."""

from _q2_10 import FULL, HYBRID, SMALL, graph, measured, page, shift_line, sigma, thirteen, words

from chb.figlib import figure


@figure("q2-10-line-through-known-ones", size=(FULL, 3.6), kind="graph",
        alt="Two graphs one above the other with the shielding across. Above, thirteen dots lie on a straight line that falls from left to right. Below, the "
            "distances of the dots from the line, a few ppm up and down.")
def fig(c):
    page(c, FULL, 3.6)
    a, b = shift_line()
    p = [(s, d) for _, _, d, s in thirteen()]
    x0, x1 = 20 * int(min(s for s, _ in p) / 20 - 1), 20 * int(max(s for s, _ in p) / 20 + 1)
    f = graph(c, (1.6, 4.0, 13.0, 8.2), (x0, x1), (0, 220), range(x0 + (-x0) % 50, x1 + 1, 50), (0, 50, 100, 150, 200), "", "measured shift / ppm")
    c.segment(f(x0, min(220, a - b * x0)) if a - b * x0 <= 220 else f((a - 220) / b, 220), f(min(x1, a / b), max(0, a - b * x1)), color=HYBRID, width=1.4)
    measured(c, [f(s, d) for s, d in p])
    words(c, 12.9, 7.6, f"$\\delta = {a:.1f} - {b:.3f}\\,\\sigma$", pos="left", color=HYBRID)
    r = [d - (a - b * s) for s, d in p]
    top = 5 * (int(max(abs(v) for v in r) / 5) + 1)
    g = graph(c, (1.6, 1.3, 13.0, 3.0), (x0, x1), (-top, top), range(x0 + (-x0) % 50, x1 + 1, 50), (-top, 0, top), "computed shielding / ppm", "", low=0.85, xat=-top)
    words(c, 1.8, 3.32, "measured minus line / ppm", pos="right", size=SMALL)
    c.segment(g(x0, 0), g(x1, 0), color=HYBRID, width=1.0)
    for (s, _), v in zip(p, r):
        c.segment(g(s, 0), g(s, v), width=0.9)
    measured(c, [g(s, v) for (s, _), v in zip(p, r)], r=0.07)
