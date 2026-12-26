"""O3, Chapter 8, fig:kie-half-way. A model: the effect against the place of the hydrogen atom on the pass."""

import math

from _o3_08 import GREY, LIGHT, curve, dot, figure, graph, largest, model, page, say
W, H = 4.5, 3.05


def rule(x):
    """The gap that is left on the pass is taken as the square of the distance from the middle; it is a model."""
    return largest(2900, 2100, 25) ** (1 - (2 * x - 1) ** 2)


HIT = (1 - math.sqrt(1 - math.log(2.4) / math.log(largest(2900, 2100, 25)))) / 2


@figure("o3-08-half-way-is-largest", size=(W, H), aspect="auto", kind="graph",
        alt="A model curve. The effect is 1 when the hydrogen atom is still at the old partner, rises to 6.9 half way, and falls to 1 at the new "
            "partner. A dashed line at 2.4 meets the curve twice, once early and once late.")
def half_way(c):
    page(c, W, H)
    f = graph(c, (1.0, 2.0, 10.9, 6.9), (0, 1), (0, 8), "", "$k_\\mathrm{H}/k_\\mathrm{D}$", [0, 0.5, 1], [0, 2, 4, 6, 8],
              xl=[r"\text{still old}", r"\text{half way}", r"\text{nearly new}"])
    curve(c, f, rule, 0, 1)
    c.segment(tuple(f(0, 2.4)), tuple(f(1, 2.4)), color=GREY, width=0.9, dash="dashed")
    dot(c, f, HIT, 2.4, "", "right", "accent")
    say(c, f(HIT, 0)[0] + 0.5, f(0, 2.4)[1] + 0.27, "early: 2.4", pos="right")
    dot(c, f, 1 - HIT, 2.4, "", "left", "accent")
    say(c, f(1 - HIT, 0)[0] - 0.5, f(0, 2.4)[1] + 0.27, "late: 2.4", pos="left")
    dot(c, f, 0.5, rule(0.5), "6.9", "above", "accent")
    model(c, 10.8, 7.35)
    for x, h in ((0.08, 0.28), (0.5, 0.5), (0.92, 0.72)):
        a, b = f(x, 0)[0] - 1.05 + (0.35 if x < 0.2 else -0.35 if x > 0.8 else 0), 0
        b = a + 2.1
        m = a + (b - a) * h
        say(c, a, 0.75, "C")
        say(c, b, 0.75, "B")
        c.text((m, 0.75), "H", color=LIGHT)
        c.segment((a + 0.2, 0.75), (m - 0.2, 0.75), color="ink", width=1.1, dash="solid" if h < 0.4 else "dotted")
        c.segment((m + 0.2, 0.75), (b - 0.2, 0.75), color="ink", width=1.1, dash="solid" if h > 0.6 else "dotted")
