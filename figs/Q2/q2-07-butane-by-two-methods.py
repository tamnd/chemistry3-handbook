"""Q2, Chapter 7, fig:cnf-two-methods. The turn of butane by two cheap methods and the curve fitted to measurements. Data: data/Q2/butane-turn, cheap.csv."""
from _q2_07 import FIELD, FULL, INK, XTB, computed, figure, fitted, graph, held, np, page, through, words


@figure("q2-07-butane-by-two-methods", size=(FULL, 3.4), aspect="auto", kind="energy-profile",
        alt="A graph with the angle of the middle bond of butane from 0 to 180 degrees and the energy above anti from 0 to 24 kJ/mol. A black line falls from 17 at 0 degrees to 3 at 60, climbs to 15 at 120 and falls to 0 at 180. Orange squares for MMFF94 and teal circles for GFN2-xTB follow it. They meet the line in the valley, start 5 and 4 above it at 0 degrees, and at 120 degrees the squares lie a little above the line and the circles 4 below it.")
def two(c):
    page(c, FULL, 3.4)
    f = graph(c, (1.0, 1.15, 9.9, 7.6), (0, 180), (0, 24), range(0, 181, 30), range(0, 25, 5), "angle of the middle bond, degrees", "energy above anti, kJ/mol")
    through(c, f, [(a, fitted(a)) for a in np.linspace(0, 180, 181)], color=INK, width=1.8)
    computed(c, [f(a, e) for a, e in held("MMFF94") if a >= 0], color=FIELD, square=True)
    computed(c, [f(a, e) for a, e in held("GFN2") if a >= 0], color=XTB)
    for y, name, col, sq in ((6.6, "MMFF94", FIELD, True), (5.95, "GFN2-xTB", XTB, False)):
        computed(c, [(10.45, y)], color=col, square=sq)
        words(c, 10.75, y, name, pos="right", gap=0, color=col)
    c.segment((10.25, 5.3), (10.65, 5.3), color=INK, width=1.8)
    words(c, 10.75, 5.3, "from measurements", pos="right", gap=0)
