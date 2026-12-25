"""P7, Chapter 13, fig:pwr-lab-order-of-the-fit. The loss at 1.80 A/cm^2, taken apart in four ways."""

import math

import numpy as np
from _p7_13 import CEILING, DOTS, MARK, REST, STEP, STRUT, THREE, TINTS, TWO, WALK, WAY, graph, page, say, tint

from chb.figlib import FULL, figure

J, U = DOTS[-1]


def line(xs, ys):
    """Slope and start of the best straight line."""
    k, m = np.polyfit(xs, ys, 1)
    return float(k), float(m)


def parts():
    """(step, resistance, way) in volts for each way of working."""
    k, u1 = line([math.log10(j) for j, _ in DOTS[:4]], [u for _, u in DOTS[:4]])
    assert round(-1000 * k) == 94
    step = REST - u1 - k * math.log10(J)
    first = (step, REST - U - step, 0)
    r, _ = line([j for j, _ in DOTS[-4:]], [u for _, u in DOTS[-4:]])
    assert round(-r, 3) == 0.103
    k, u1 = line([math.log10(j) for j, _ in DOTS], [u - r * j for j, u in DOTS])
    assert round(-1000 * k) in (39, 40)
    second = (REST - u1 - k * math.log10(J), -r * J, 0)
    both = (REST - TWO[0] + TWO[1] * math.log10(J), TWO[2] * J, 0)
    u1, b, r = THREE
    three = (REST - u1 + b * math.log10(J), r * J, b * math.log10(1 / (1 - J / CEILING)))
    return first, second, both, three


@figure("p7-13-lab-order-of-the-fit", size=(FULL, 3.0), kind="graph",
        alt="Four bars that hang from 1.18 volts down to about 0.62. Step first: step 0.47, resistance 0.09. Resistance first: step 0.39, resistance 0.19. All at once: step 0.44, resistance 0.12. With a ceiling: step 0.45, resistance 0.06, way 0.05. A level line marks the measured voltage.")
def order(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 4), (0.5, 1.2), (1.4, 1.35, 11.0, 6.9), (), (0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2), "", "voltage of one cell, V", yl=["0.5", "0.6", "0.7", "0.8", "0.9", "1.0", "1.1", "1.2"])
    for k, (all3, words) in enumerate(zip(parts(), (("step", "first"), ("resistance", "first"), ("all", "at once"), ("with", "a ceiling")), strict=True)):
        assert abs(sum(all3) - (REST - U)) < 0.013
        u = REST
        for v, colour, name in zip(all3, (STEP, WALK, WAY), ("step ", "", ""), strict=True):
            if v == 0:
                continue
            a, b = f(k + 0.17, u - v), f(k + 0.83, u)
            c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=colour, width=0.7, fill=tint(colour, TINTS[colour]), layer=MARK)
            c.text(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), name + f"{v:.2f}")
            u -= v
        for n, w in enumerate(words):
            c.text((f(k + 0.5, 0)[0], 0.95 - 0.45 * n), STRUT + w)
    c.segment(f(0, U), f(4, U), width=0.9, dash="dashed", layer=MARK)
    say(c, (11.15, f(0, U)[1]), "measured", gap=0)
    say(c, (11.15, f(0, 0.95)[1]), "step", gap=0, color=STEP)
    say(c, (11.15, f(0, 0.745)[1]), "resistance", gap=0, color=WALK)
    say(c, (11.15, f(0, 0.682)[1]), "way", gap=0, color=WAY)
