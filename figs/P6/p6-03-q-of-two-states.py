"""P6, Chapter 3, fig:prt-q-of-two-states. The sum of two states against the temperature."""

from _p6_03 import FACTOR, FULL, GREY, MARK, SMALL, TABLE, graph, mole, page, words

from chb.figlib import figure


@figure("p6-03-q-of-two-states", size=(FULL, 2.8), kind="graph",
        alt="The sum q against the temperature from 0 to 1000 K for two states with a gap of 1 kJ/mol. It starts "
            "at one, stays flat for a short way, climbs fast near 50 to 100 K, and bends towards two, which is a "
            "dashed line. Five points show 1.09, 1.30, 1.55, 1.67 and 1.89.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.4, 1.35, 12.6, 6.0), (0, 1050), (0.9, 2.08), (50, 100, 200, 300, 1000), (1, 1.5, 2),
              "temperature / K", "sum $q$")
    c.segment(f(0, 2), f(1050, 2), color=GREY, width=0.9, dash="dashed")
    f.curve(lambda t: mole(t)[0] if t > 3 else 1, 0, 1050, color=FACTOR, width=1.5, n=500)
    for t, row in TABLE.items():
        c.circle(f(t, row[0]), 0.08, color=FACTOR, width=0.5, fill=FACTOR, layer=MARK)
        p = f(t, row[0])
        if t < 1000:
            words(c, p[0] + 0.18, p[1] - 0.18, f"{row[0]:.4f}", pos="right", size=SMALL)
        else:
            words(c, p[0], p[1] - 0.35, f"{row[0]:.4f}", size=SMALL)
    words(c, *f(560, 2.045), "both doors open", color=GREY, size=SMALL)
