"""P6, Chapter 6, fig:oph-heat-free. The heat that normal hydrogen sets free when it rests at a temperature."""

from _p6_06 import BOIL, ENERGY, FACTOR, FULL, MARK, SMALL, curve, graph, page, set_free, words

from chb.figlib import figure


@figure("p6-06-heat-of-the-change", size=(FULL, 2.9), kind="graph",
        alt="Heat set free for one mole against 0 to 300 kelvin. The line is flat at 1064 joules below 20 kelvin and falls: 740 at 50, "
            "353 at 77, 178 at 100, 31 at 150, 4 at 200 and nothing at 300. A dashed line at 903 marks the heat of boiling.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.8, 1.35, 12.9, 6.5), (0, 300), (0, 1200), [0, 50, 100, 150, 200, 250, 300], [0, 400, 800, 1200], "$T$ / K",
              "heat set free, J/mol")
    c.segment(g(0, BOIL), g(300, BOIL), color=FACTOR, width=1.0, dash="dashed")
    words(c, *g(298, BOIL + 70), "to boil the liquid: 903", pos="left", size=SMALL, color=FACTOR)
    curve(c, g, set_free, 4, 300, ENERGY, width=1.9)
    for t, v in ((20, 1062), (50, 740), (77, 353), (100, 178), (150, 31), (200, 4)):
        assert abs(set_free(t if t != 77 else 77.36) - v) < 0.6, (t, set_free(t))
        x, y = g(t, v)
        c.circle((x, y), 0.08, color=ENERGY, fill="white", width=1.1, layer=MARK)
        words(c, x + 0.17, y + 0.22, str(v), pos="right", size=SMALL, color=ENERGY)
