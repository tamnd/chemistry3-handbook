"""P3, Chapter 5, fig:low-area, the still picture of interactive/p3-area-from-cold. The area up to 100 K, and the entropy that it gives."""

from _p3_05 import ENTROPY, SOLID, YRATIO, S, curve, dot, draw, grey, page, physics, ratio, tint, top, under, words

from chb.figlib import FULL, figure


@figure("p3-05-area-from-cold", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two graphs side by side. On the left the heat capacity divided by the temperature, with a dark area from 0 to 100 K. On the right the entropy against the temperature, which climbs from 0 "
            "to 215 at 395 K, with a point at 100 K and 62.42.")
def area(c):
    page(c, FULL, 2.9)
    T = 100.0
    assert round(S(T), 2) == 62.42
    f = physics.Frame(c, (0, 400), (0, 0.9), box=(0.95, 1.1, 6.3, 6.4))
    under(c, f, curve(ratio, 0, T), tint(ENTROPY, 0.55))
    f.axes("", "", "", "", xticks=(0, 100, 200, 300, 400), yticks=(0, 0.2, 0.4, 0.6, 0.8))
    draw(c, f, [(t, ratio(t)) for t, _, _ in SOLID], ENTROPY)
    words(c, *(f(53, 0.28)), "62.42", ENTROPY)
    top(c, 7.0, YRATIO)
    g = physics.Frame(c, (0, 400), (0, 225), box=(7.9, 1.1, 13.1, 6.4))
    g.axes("", "", "", "", xticks=(0, 100, 200, 300, 400), yticks=(0, 50, 100, 150, 200))
    draw(c, g, curve(S, 0, SOLID[-1][0]), ENTROPY)
    for p, q in (((T, 0), (T, S(T))), ((0, S(T)), (T, S(T)))):
        c.segment(tuple(g(*p)), tuple(g(*q)), color="muted", width=0.8, dash="dashed")
    dot(c, g(T, S(T)), ENTROPY, 0.09)
    words(c, *(g(T, S(T)) + (0.2, -0.15)), "62.42 at 100 K", ENTROPY, pos="right")
    top(c, 7.0, r"$S_\mathrm{m}$ \strut in J/(mol K)", 7.0)
    grey(c, 3.6, 0.35, "temperature in K")
    grey(c, 10.5, 0.35, "temperature in K")
