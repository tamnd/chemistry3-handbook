"""P6, Chapter 11, fig:rdf-two-curves. The pair curve and the potential of mean force of argon."""

from _p6_11 import ARGON, ENERGY, FACTOR, FULL, GREY, graph, log, page, smooth_energy, through, words

from chb.figlib import figure


@figure("p6-11-two-curves-that-differ", size=(FULL, 3.0), kind="graph",
        alt="Two curves in kelvin against the distance from 0.3 to 1.0 nanometre. The pair curve, dashed, has its lowest "
            "point of minus 118 at 0.39 and comes back to zero slowly. The potential of mean force has its lowest point of "
            "minus 97 at 0.364, a hill of plus 48 at 0.519 and a second valley of minus 21 at 0.70.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.6, 1.35, 10.0, 6.7), (0.3, 1.0), (-130, 90), (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0), (-100, -50, 0, 50), "distance $r$ / nm", "energy over $k$ / K")
    c.segment(f(0.3, 0), f(1.0, 0), color=GREY, width=0.9)
    u = [(0.3 + 0.002 * i, smooth_energy(0.3 + 0.002 * i)) for i in range(351)]
    through(c, f, [q for q in u if q[1] <= 90], color=ENERGY, width=1.6, dash="dashed")
    w = [(x, -85 * log(v)) for x, v in ARGON if x > 0.3 and v > 0 and -85 * log(v) <= 90]
    through(c, f, w, color=FACTOR, width=1.8)
    at = lambda x: min(w, key=lambda q: abs(q[0] - x))[1]
    assert [round(at(x)) for x in (0.364, 0.519, 0.699)] == [-97, 48, -21] and round(smooth_energy(0.519)) == -39
    words(c, 10.2, f(0, 14)[1], "potential of", pos="right", color=FACTOR)
    words(c, 10.2, f(0, 14)[1] - 0.45, "mean force", pos="right", color=FACTOR)
    words(c, f(0.45, 0)[0] + 0.15, f(0, -95)[1], "the pair", pos="right", color=ENERGY)
    words(c, f(0.519, 0)[0], f(0, 62)[1], "hill: the others push", color=FACTOR)
