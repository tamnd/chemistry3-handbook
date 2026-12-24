"""P6, Chapter 3, fig:prt-zero-to-ln2. The entropy of two states against the temperature."""

from _p6_03 import FULL, GREY, MANY, MARK, SMALL, TABLE, R, graph, log, mole, page, words

from chb.figlib import figure


@figure("p6-03-entropy-from-zero-to-ln2", size=(FULL, 2.8), kind="graph",
        alt="The entropy of a mole with two states against the temperature from 0 to 1000 K. It starts at zero, "
            "climbs fast between 20 and 150 K and bends towards 5.76 J/(K mol), a dashed line. Points stand at "
            "2.37, 4.49, 5.40, 5.60 and 5.75.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.4, 1.35, 11.2, 6.0), (0, 1050), (0, 6.3), (0, 200, 400, 600, 800, 1000), (0, 2, 4, 6), "temperature / K",
              "entropy / (J/(K mol))")
    end = R * log(2)
    assert round(end, 2) == 5.76
    c.segment(f(0, end), f(1050, end), color=GREY, width=0.9, dash="dashed")
    words(c, 11.4, f(0, end)[1], "$R\\ln2$", pos="right", color=GREY)
    f.curve(lambda t: mole(t)[4] if t > 3 else 0, 0, 1050, color=MANY, width=1.5, n=500)
    for t, row in TABLE.items():
        c.circle(f(t, row[3]), 0.08, color=MANY, width=0.5, fill=MANY, layer=MARK)
        words(c, *(f(t, row[3]) + ((0.2, -0.2) if t < 200 else (0.05, -0.35))), f"{row[3]:.2f}", pos="right" if t < 200 else "center", size=SMALL)
    words(c, *f(560, 1.1), "one way in the cold, $2^N$ ways in the heat", color=GREY, size=SMALL, pos="center")
