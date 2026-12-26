"""P6, Chapter 10, fig:vir-nine-numbers. Nine values of B for argon."""

from _p6_10 import FULL, GREY, NINE, graph, measured, page, words

from chb.figlib import figure


@figure("p6-10-nine-numbers", size=(FULL, 2.6), kind="graph",
        alt="Nine dots against the temperature from 100 to 700 kelvin. The first is at minus 183 cubic centimetres per mole. "
            "They rise steeply at first and then slowly, pass zero near 400 kelvin, and end at plus 15.")
def fig(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.6, 1.25, 12.7, 5.6), (0, 750), (-200, 40), range(0, 701, 100), (-200, -150, -100, -50, 0), "temperature / K", "$B(T)$ / (cm³/mol)")
    c.segment(f(0, 0), f(750, 0), color=GREY, width=0.9, dash="dashed")
    measured(c, [f(t, b) for t, b in NINE], r=0.09)
    for t, s, dx, dy in ((100, "−182.7", 0.2, 0), (400, "−0.8", -0.2, -0.36), (700, "15.1", -0.3, 0.33)):
        words(c, f(t, 0)[0] + dx, f(0, dict(NINE)[t])[1] + dy, s, pos="right")
    words(c, *f(560, -30), "ideal gas: zero", color=GREY)
