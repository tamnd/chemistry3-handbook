"""P6, Chapter 3, fig:prt-a-u-ts. The energy, TS and the Helmholtz energy of a mole with two states."""

from _p6_03 import ENERGY, FACTOR, FULL, MANY, R, graph, log, mole, page, words

from chb.figlib import figure


@figure("p6-03-a-u-ts", size=(FULL, 3.0), kind="graph",
        alt="Three curves against the temperature from 0 to 400 K. The energy, a full line, climbs from zero and "
            "stays below 500 J/mol. TS, a dashed line, climbs without end to 2.2 kJ/mol. The Helmholtz energy, a "
            "dotted line, falls from zero to minus 1.8 kJ/mol. A bar at 300 K shows that it is the first less the "
            "second.")
def f(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.6, 1.2, 10.4, 6.6), (0, 400), (-2.0, 2.4), (0, 100, 200, 300, 400), (-2, -1, 0, 1, 2), "temperature / K",
              "kJ/mol", low=0.75)
    u = lambda t: mole(t)[2] / 1000 if t > 3 else 0.0
    ts = lambda t: t * mole(t)[4] / 1000 if t > 3 else 0.0
    a = lambda t: -R * t * log(mole(t)[0]) / 1000 if t > 3 else 0.0
    assert abs(a(300) + 1.279) < 6e-4 and abs(u(300) - ts(300) - a(300)) < 1e-9 and abs(ts(300) - 1.680) < 6e-4
    c.segment(f(0, 0), f(400, 0), width=0.7)
    f.curve(u, 0, 400, color=ENERGY, width=1.5)
    f.curve(ts, 0, 400, color=MANY, width=1.5, dash="dashed")
    f.curve(a, 0, 400, color=FACTOR, width=1.8, dash="dotted")
    for g, s, color in ((u, "energy $U$", ENERGY), (ts, "$TS$", MANY), (a, "$A = U - TS$", FACTOR)):
        words(c, 10.6, f(0, g(400))[1], s, pos="right", color=color)
    x = f(300, 0)[0]
    c.arrow((x, f(0, ts(300))[1]), (x, f(0, u(300))[1]), width=0.9)
    c.arrow((x, f(0, 0)[1]), (x, f(0, a(300))[1]), width=0.9)
    words(c, x - 0.15, f(0, 1.05)[1], "1.28", pos="left")
    words(c, x - 0.15, f(0, -0.62)[1], "1.28", pos="left")
