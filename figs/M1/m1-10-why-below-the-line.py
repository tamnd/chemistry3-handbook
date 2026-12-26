"""M1, Chapter 10: why below the line."""

from _m1_10 import ONE, THREE, TWO, dot, graph, lines, page, samples, words

from chb.figlib import FULL, figure


H = 2.6


@figure("m1-10-why-below-the-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="Measured over expected mass against the monomers for each agent, from 0 to 150. A line for a wrong column stays at 0.9. A line for all chains from the starter falls from 1 to 0.62. "
            "The four measured points fall from 1.06 at 25 to 0.83 at 150 and lie between the two at the right.")
def below(c):
    page(c, FULL, H)
    f = graph(c, (0, 150), (0.5, 1.1), (1.4, 1.2, 9.2, 5.75), (0, 25, 50, 75, 100, 125, 150), (0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1), "monomers for each agent", "mass, over the expected one")
    f.curve(lambda x: 1, 0, 150, color="muted", width=1.1, n=2)
    chains = 2 * 0.64 * (1 + 0.63) / 2
    assert [round(1 / (1 + chains * s), 3) for s in (0.6, 0.4, 0.2, 0.1)] == [0.615, 0.706, 0.827, 0.906]
    f.curve(lambda x: 1 / (1 + chains * 0.004 * x), 0, 150, color=TWO, width=1.8, dash="dashed", n=80)
    f.curve(lambda x: 0.9, 0, 150, color=THREE, width=1.8, dash="dotted", n=2)
    for m, s, x, mass, want in samples():
        if abs(s / m - 0.004) < 1e-6:
            dot(c, f(m, mass / want))
    lines(c, 9.5, f(0, 0.945)[1], ("a column that reads", "a tenth too low"), THREE, "right")
    words(c, 9.5, f(0, 0.8)[1], "the four samples", ONE, "right")
    lines(c, 9.5, f(0, 0.635)[1], ("all chains that the", "starter can make"), TWO, "right")
