"""P6, Chapter 6, fig:oph-check-odd. Check question: three made-up gases and their first steps."""

from _p6_06 import ENERGY, FULL, SMALL, STORE, curve, graph, mixed, one_kind, page, words

from chb.figlib import figure

GASES = (("A", 40, lambda t: one_kind(t, 20)), ("B", 40, lambda t: mixed(t, 0.25, 20)), ("C", 110, lambda t: one_kind(t, 55)))


@figure("p6-06-check-what-is-odd", size=(FULL, 2.5), kind="graph",
        alt="Three panels from 0 to 200 kelvin. Gas A: mark at 40 kelvin, the line rises below the mark and has a hump. Gas B: mark at 40 "
            "kelvin, the line is at 0.1 at half the mark, rises slowly and has no hump. Gas C: mark at 110 kelvin, the line rises "
            "below the mark and has a hump.")
def f(c):
    page(c, FULL, 2.5)
    for i, (name, step, fn) in enumerate(GASES):
        x = 0.95 + 4.3 * i
        g = graph(c, (x, 1.25, x + 3.55, 5.2), (0, 200), (0, 1.25), [0, 50, 100, 150, 200], [0, 0.5, 1], "$T$ / K", None)
        curve(c, g, fn, 2, 200, STORE, width=1.8)
        c.segment(g(step, 0), g(step, 0.17), color=ENERGY, width=2.4)
        words(c, *g(step + 7, 0.09), "step", pos="right", size=SMALL, color=ENERGY)
        words(c, x + 1.77, 5.75, f"gas {name}, invented")
    assert round(mixed(20, 0.25, 20), 1) == 0.1 and round(one_kind(20, 20), 1) == round(one_kind(55, 55), 1) == 1.1
