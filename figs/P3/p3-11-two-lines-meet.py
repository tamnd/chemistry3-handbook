"""P3, Chapter 11, fig:osm-two-lines. The curve of the ice and the curve of the salt close the field of the brine."""

from _p3_11 import BRINE, EDGE, HYDRATE, ICE, LOWERINGS, LOWEST, SOLUBLE, dot, draw, graph, ice_curve, page, percent, salt_curve, tint, words

from chb.figlib import WIDE, figure


@figure("p3-11-two-lines-meet", size=(WIDE, 3.3), aspect="auto", kind="graph",
        alt="Temperature against percent of salt, with dots of measured values. The curve of ice falls from 0 degrees at 0 percent. The curve of the salt stands almost upright near 25 percent. They meet at minus 21.1 degrees and 23.3 percent. The space between them is the field of the brine.")
def two(c):
    page(c, WIDE, 3.3)
    f = graph(c, (0, 30), (-25, 20), (1.4, 1.25, 10.3, 7.35), [0, 5, 10, 15, 20, 25, 30], [-20, -10, 0, 10, 20], "percent of salt", "°C", left=0.7)
    ice, salt = ice_curve(), salt_curve(20)
    c.path([tuple(f(*p)) for p in ice + salt + [(0, 20)]], closed=True, fill=tint(BRINE, 0.86), color=None)
    draw(c, f, ice, ICE, 2.0)
    draw(c, f, salt, HYDRATE, 2.0)
    for m, q in LOWERINGS["NaCl"]:
        if m >= 0.2 and m < 5.19:
            dot(c, f(percent(m), -m * q), ICE, 0.075)
    for _, t, m in SOLUBLE:
        if -21 < t <= 20:
            dot(c, f(percent(m), t), HYDRATE, 0.075)
    dot(c, f(EDGE, LOWEST), "ink", 0.1)
    words(c, *f(12, 8), "brine", BRINE, size="normalsize")
    words(c, *f(6.2, -12.5), "here ice comes out", ICE, size="footnotesize")
    words(c, *f(28.1, -7), "here salt", HYDRATE, size="footnotesize")
    words(c, *f(28.1, -10), "comes out", HYDRATE, size="footnotesize")
    words(c, *f(EDGE - 0.7, LOWEST - 1.2), "−21.1 °C and 23.3 percent", pos="left", size="footnotesize")
