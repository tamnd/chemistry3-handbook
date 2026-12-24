"""P6, Chapter 3, fig:prt-climbs-to-half. The energy of two states against the temperature."""

from _p6_03 import ENERGY, FULL, GREY, SMALL, graph, mole, page, words

from chb.figlib import figure


@figure("p6-03-energy-climbs-to-half", size=(FULL, 2.8), kind="graph",
        alt="The energy of a mole with two states against the temperature from 0 to 600 K. It is flat near zero, "
            "steep near 50 K, and bends towards 500 J/mol, half the gap, a dashed line. Steps show that the first "
            "hundred kelvins bring 231 J, the second 123 J and the third 47 J.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.6, 1.35, 12.6, 6.0), (0, 600), (0, 540), (0, 100, 200, 300, 400, 500, 600), (0, 250, 500),
              "temperature / K", "energy / (J/mol)")
    c.segment(f(0, 500), f(600, 500), color=GREY, width=0.9, dash="dashed")
    words(c, *f(120, 520), "half the gap", color=GREY, size=SMALL)
    f.curve(lambda t: mole(t)[2] if t > 3 else 0, 0, 600, color=ENERGY, width=1.5, n=300)
    last = 0.0
    for t, gain in ((100, 231), (200, 123), (300, 47)):
        now = mole(t)[2]
        assert abs(now - last - gain) < 0.6
        c.segment(f(t - 100, last), f(t, last), color="ink", width=0.7, dash="dotted")
        c.arrow(f(t, last), f(t, now), color="ink", width=1.0)
        words(c, f(t, 0)[0] + 0.12, f(0, (now + last) / 2 - 8)[1], f"{gain} J", pos="right")
        last = now
