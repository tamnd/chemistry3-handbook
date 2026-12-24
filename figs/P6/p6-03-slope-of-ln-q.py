"""P6, Chapter 3, fig:prt-slope. The logarithm of the sum and its tangent at 300 K."""

from _p6_03 import ENERGY, FACTOR, FULL, GREY, MARK, R, graph, log, mole, page, words

from chb.figlib import figure


@figure("p6-03-slope-of-ln-q", size=(FULL, 2.8), kind="graph",
        alt="The logarithm of q for two states against the temperature from 0 to 600 K. It climbs from zero, steep "
            "at first, and bends towards 0.69. A straight line touches the curve at 300 K, where the logarithm is "
            "0.513.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.4, 1.35, 9.6, 6.0), (0, 600), (0, 0.72), (0, 100, 200, 300, 400, 500, 600), (0, 0.2, 0.4, 0.6),
              "temperature / K", "$\\ln q$")
    slope = (log(mole(301)[0]) - log(mole(299)[0])) / 2
    assert abs(slope - 0.000536) < 5e-7 and abs(R * 300**2 * slope - 401) < 0.6
    c.segment(f(0, log(2)), f(600, log(2)), color=GREY, width=0.8, dash="dotted")
    f.curve(lambda t: log(mole(t)[0]) if t > 3 else 0, 0, 600, color=FACTOR, width=1.5, n=300)
    here = log(mole(300)[0])
    c.segment(f(40, here - 260 * slope), f(560, here + 260 * slope), color=ENERGY, width=1.2, dash="dashed")
    c.circle(f(300, here), 0.09, color=ENERGY, width=0.5, fill=ENERGY, layer=MARK)
    words(c, 9.8, 5.75, "$\\ln2$", pos="right", color=GREY)
    words(c, 9.9, 4.6, "slope at 300 K:", pos="right", color=ENERGY)
    words(c, 9.9, 4.05, "$5.36\\times10^{-4}$ for 1 K", pos="right", color=ENERGY)
    words(c, 9.9, 3.1, "times $RT^2$:", pos="right", color=ENERGY)
    words(c, 9.9, 2.55, "401 J/mol", pos="right", color=ENERGY)
