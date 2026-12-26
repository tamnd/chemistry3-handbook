"""P7, Chapter 13, fig:pwr-stack-of-losses. The curve of the fuel cell, with each loss as a band under the voltage at rest."""

from _p7_13 import CEILING, DOTS, MARK, REST, STEP, THREE, TINTS, WALK, WAY, curve, graph, losses, measured, page, say, tint

from chb.figlib import BACK, FULL, figure

J = [0.01 * 1.02**k for k in range(300) if 0.01 * 1.02**k < 1.86] + [1.86]


@figure("p7-13-stack-of-losses", size=(FULL, 3.3), kind="graph",
        alt="Voltage from 0.5 to 1.2 volts against current density from 0 to 2 amperes for each square centimetre. A level line at 1.18 is the voltage at rest. Under it a broad band, the step, reaches down to about "
            "0.73 at the right. Under it lie a thin wedge, the resistance, and a wedge that opens late, the way. Fifteen dots lie on the lower edge, from 0.87 to 0.62.")
def stack(c):
    page(c, FULL, 3.3)
    f = graph(c, (0, 2), (0.5, 1.2), (1.3, 1.25, 11.0, 7.4), (0, 0.5, 1, 1.5, 2), (0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2), "current density, A/cm²", "voltage of one cell, V", yl=["0.5", "0.6", "0.7", "0.8", "0.9", "1.0", "1.1", "1.2"], grid=False)
    edges = [[(j, REST) for j in J]]
    for k in range(3):
        edges.append([(j, REST - sum(losses(j)[: k + 1])) for j in J])
    for a, b, colour in zip(edges, edges[1:], (STEP, WALK, WAY), strict=False):
        c.path([f(*p) for p in a] + [f(*p) for p in reversed(b)], closed=True, color=None, fill=tint(colour, TINTS[colour]), layer=BACK)
    for e in edges[1:3]:
        c.curve([f(*p) for p in e], color="ink", width=0.6)
    c.segment(f(0, REST), f(2, REST), width=1.0)
    c.curve([f(j, curve(j, THREE, CEILING)) for j in J], color="ink", width=1.4)
    measured(c, [f(j, u) for j, u in DOTS], r=0.08)
    say(c, f(0.9, 0.95), "the step", pos="center")
    say(c, f(1.86, REST), "at rest 1.18", pos="above", gap=3)
    for at, words, u in ((sum(losses(1.86)[:1]) + losses(1.86)[1] / 2, "resistance", 0.735), (sum(losses(1.86)[:2]) + losses(1.86)[2] / 2, "way", 0.635)):
        c.segment(f(1.84, REST - at), f(2.05, u), width=0.6, color="muted", layer=MARK)
        say(c, f(2.05, u), words, gap=2)
    say(c, f(1.0, 0.6), "measured", pos="center")
    c.arrow(f(1.0, 0.622), f(1.075, 0.681), width=0.7)
