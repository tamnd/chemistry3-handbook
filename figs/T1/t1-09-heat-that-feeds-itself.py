"""T1, Chapter 9, Section 5. Heat made and heat taken against the temperature of the box. An own model without numbers."""

from _t1_09 import ENERGY, FULL, GREY, WATER, curve, dot, figure, math, page, plot, words

H = 2.9
def made(t):
    return 1.2 + 0.35 * math.exp(0.4 * t)


def taken(t):
    return 1.35 * (t - 1.2)


@figure("t1-09-heat-that-feeds-itself", size=(FULL, H), kind="graph",
        alt="A graph of heat in each second against the temperature of the box. The red curve, heat that the reaction makes, bends upwards, steeper and steeper. The blue straight line is the heat that the cooling takes. They cross twice. At the lower crossing two small arrows point towards it: the box comes back. At the upper crossing an arrow points away to higher temperatures: nothing holds it.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.0, 0.95, 12.3, 6.2), (0, 10), (0, 11), (), (), "temperature of the box", "heat in each second", drop=0.4)
    curve(c, at, made, 0, 8.2, ENERGY, 2.2)
    curve(c, at, taken, 1.2, 9.3, WATER, 2.0)
    cuts = []
    for lo, hi in ((1.2, 5), (5, 9)):
        sign = made(lo) > taken(lo)
        for _ in range(50):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if (made(m) > taken(m)) == sign else (lo, m)
        cuts.append(lo)
    for t in cuts:
        dot(c, at(t, taken(t)), "ink", 0.12)
        c.segment(at(t, 0), at(t, taken(t)), color=GREY, width=0.8, dash="dashed")
    low, high = cuts
    base = at(0, 0)[1] + 0.35
    c.arrow((at(low, 0)[0] - 1.1, base), (at(low, 0)[0] - 0.12, base), color=WATER, width=1.6)
    c.arrow((at(low, 0)[0] + 1.1, base), (at(low, 0)[0] + 0.12, base), color=WATER, width=1.6)
    c.arrow((at(high, 0)[0] - 0.12, base), (at(high, 0)[0] - 1.1, base), color=WATER, width=1.6)
    c.arrow((at(high, 0)[0] + 0.12, base), (at(high, 0)[0] + 1.9, base), color=ENERGY, width=2.2)
    words(c, at(low, 0)[0] + 0.15, at(0, 0.0)[1] + 0.8, "it comes back", pos="right", colour=WATER)
    words(c, at(high, 0)[0] + 0.15, at(0, 0.0)[1] + 0.8, "nothing holds it", pos="right", colour=ENERGY)
    words(c, at(7.8, 0)[0], at(0, 10.2)[1], "the reaction makes", pos="left", colour=ENERGY)
    words(c, at(8.6, 0)[0], at(0, 7.6)[1], "the cooling takes", pos="right", colour=WATER)
