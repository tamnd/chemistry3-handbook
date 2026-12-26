"""M1, Chapter 8, fig:cei-against-concentration. The ceiling temperature for the numbers of styrene from 0.001 mol/L to the pure liquid."""

from _m1_08 import FULL, ONE, PURE, W, ceiling, dot, drops, figure, graph, math, page, words

MARKS = ((0.01, "164"), (0.1, "223"), (1, "301"), (PURE, "400"))
assert [f"{ceiling(m):.0f}" for m, _ in MARKS] == [t for _, t in MARKS]


@figure("m1-08-ceiling-against-concentration", size=(FULL, 2.7), kind="graph",
        alt="Ceiling temperature against the concentration of the monomer, from 0.001 to 10 moles per litre in steps of ten. The line climbs from 118 over 164, 223 and 301 to 400 degrees Celsius for the pure liquid. Under the line chains can grow, over it they open.")
def f(c):
    page(c, FULL, 2.7)
    box = (1.5, 1.15, W - 0.5, 6.25)
    g = graph(c, (-3, 1.25), (50, 450), box, [-3, -2, -1, 0, 1], [100, 200, 300, 400], "monomer, mol/L", "ceiling temperature, °C",
              xl=["0.001", "0.01", "0.1", "1", "10"])
    end = math.log10(PURE)
    xs = [-3 + (end + 3) * k / 60 for k in range(61)]
    line = [tuple(g(x, ceiling(10 ** x))) for x in xs]
    c.path(line, color=ONE, width=1.9)
    drops(c, g(end, 50), g(end, ceiling(PURE)), "muted")
    for m, t in MARKS:
        p = g(math.log10(m), ceiling(m))
        dot(c, p, "open" if m == PURE else "full")
        words(c, p[0] - 0.12, p[1] + 0.32, t)
    words(c, *g(-1.7, 360), "chains open")
    words(c, *g(-0.2, 130), "chains can grow")
    words(c, *(g(end, 85) + (-0.12, 0)), "pure", "mutedtext", "left")
