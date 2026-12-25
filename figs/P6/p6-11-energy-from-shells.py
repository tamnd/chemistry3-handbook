"""P6, Chapter 11, fig:rdf-energy-shells. The energy of an argon atom from each distance."""

from _p6_11 import ARGON, ENERGY, FACTOR, FULL, GREY, RHO, SMOOTH, graph, page, pi, rect, smooth_energy, through, words

from chb.figlib import figure


@figure("p6-11-energy-from-shells", size=(FULL, 3.4), kind="graph",
        alt="Two graphs with one distance scale, 0.3 to 1.1 nanometres. Top: the measured curve with its peak at 0.364, and "
            "the pair curve, dashed, with its deepest point at 0.39. Bottom: columns for shells of 0.02 nanometre. The first "
            "is above zero, those from 0.36 to 0.52 go deep below it, and the later ones get small.")
def fig(c):
    page(c, FULL, 3.4)
    f = graph(c, (1.7, 5.25, 11.2, 8.0), (0.3, 1.1), (0, 3.4), (), (0, 1, 2, 3), "", "$g(r)$")
    through(c, f, ARGON, color=FACTOR, width=1.8, least=0.3)
    u = [(0.3 + 0.002 * i, smooth_energy(0.3 + 0.002 * i)) for i in range(401)]
    h = lambda x, v: (f(x, 0)[0], 6.65 + v / 118 * 1.15)
    c.path([h(x, v) for x, v in u if -118 <= v <= 110], color=ENERGY, width=1.5, dash="dashed")
    words(c, f(0.375, 0)[0] + 0.35, 7.7, "$g(r)$, measured", pos="right", color=FACTOR)
    words(c, f(0.45, 0)[0], 5.6, "energy of a pair", pos="right", color=ENERGY)
    f = graph(c, (1.7, 1.35, 11.2, 4.25), (0.3, 1.1), (-130, 50), (0.3, 0.5, 0.7, 0.9, 1.1), (-100, -50, 0, 50), "distance $r$ / nm", "K for an atom")
    c.segment(f(0.3, 0), f(1.1, 0), color=GREY, width=0.9)
    d = ARGON[1][0] - ARGON[0][0]
    part = lambda a, b: sum(2 * pi * RHO * x * x * v * smooth_energy(x) * d for x, v in ARGON if a < x <= b and v > 0)
    got = [part(0.30 + 0.02 * i, 0.32 + 0.02 * i) for i in range(40)]
    for i, v in enumerate(got):
        if abs(v) > 0.5:
            (x0, y0), (x1, y1) = f(0.302 + 0.02 * i, 0), f(0.318 + 0.02 * i, v)
            rect(c, x0, min(y0, y1), x1, max(y0, y1), color=ENERGY, fill=ENERGY, k=0.6, width=0.7)
    total = part(0, 2.5) - 8 * pi * RHO * SMOOTH[1] * SMOOTH[0] ** 6 / (3 * 2.5**3)
    print("sum", total, "first shell", part(0, 0.519), [round(v) for v in got[:14]])
    assert round(total, -1) == -690
    words(c, f(0.72, 0)[0], 2.35, "all distances together: −690 K", pos="right", color=ENERGY)
