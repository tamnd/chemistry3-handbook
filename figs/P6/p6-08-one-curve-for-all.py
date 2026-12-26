"""P6, Chapter 8, fig:qui-one-curve. The heats of eleven solids on one curve."""

from _p6_08 import FACTOR, FULL, GREY, HEAT, SMALL, STEP_OF, TEN, WAY, curve, dots, graph, one_step, page, words
from _p6_08 import THREE_R as FULL_HEAT

from chb.figlib import figure


@figure("p6-08-one-curve-for-all", size=(FULL, 3.1), kind="graph",
        alt="Heat in parts of 3R from 0 to 1.1 against T divided by the step, from 0 to 2. The computed line rises steeply between 0.1 and "
        "0.5 and flattens near 1. Most dots lie near it. Two of silicon and beryllium lie under it, two of boron far under it, and at the right the dots lie above "
        "it.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(
        c,
        (1.3, 1.35, 12.9, 7.0),
        (0, 2),
        (0, 1.2),
        [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2],
        [0, 0.2, 0.4, 0.6, 0.8, 1],
        "$T/\\theta_\\mathrm{E}$",
        "heat in parts of $3R$",
    )
    c.segment(g(0, 1), g(2, 1), color=GREY, width=1.0, dash="dashed")
    curve(c, g, one_step, 0.02, 2, FACTOR, "one step for all atoms", (0.9, 0.7), width=1.8)
    cold = [(100 / STEP_OF[s], HEAT[s][100.0] / FULL_HEAT) for s in TEN if 100 / STEP_OF[s] < 2]
    warm = [(t / STEP_OF[s], HEAT[s][t] / FULL_HEAT) for s in TEN for t in (200.0, 298.15) if t / STEP_OF[s] < 2]
    assert all(-0.09 < y - one_step(x) < 0.12 for x, y in warm)
    dots(c, g, warm, r=0.075)
    dots(c, g, cold, r=0.045, color=WAY)
    dots(c, g, [(1.18, 0.33)], r=0.045, color=WAY)
    boron = [(t / STEP_OF["B"], HEAT["B"][t] / FULL_HEAT) for t in (100.0, 200.0, 298.15)]
    assert [f"{abs(one_step(x) - y):.2f}" for x, y in boron] == ["0.00", "0.15", "0.19"]
    dots(c, g, boron[:1], r=0.045, color=WAY)
    dots(c, g, boron[1:], r=0.075)
    c.segment(g(boron[1][0] + 0.02, boron[1][1] - 0.01), g(0.53, 0.2), color=GREY, width=0.6)
    c.segment(g(boron[2][0] + 0.01, boron[2][1] - 0.03), g(0.56, 0.25), color=GREY, width=0.6)
    words(c, *g(0.55, 0.19), "boron", pos="right", size=SMALL)
    words(c, *g(1.22, 0.33), "at 100 K, used for the step", pos="right", color=WAY)
    dots(c, g, [(1.18, 0.23)])
    words(c, *g(1.22, 0.23), "at 200 and at 298 K", pos="right")
    si, al = 298.15 / STEP_OF["Si"], 200 / STEP_OF["Al"]
    assert abs(si - al) < 0.05 and abs(HEAT["Si"][298.15] - HEAT["Al"][200.0]) < 1.4
    y = HEAT["Si"][298.15] / FULL_HEAT
    c.segment(g(si + 0.01, y - 0.03), g(0.85, 0.50), color=GREY, width=0.6)
    c.segment(g(al, HEAT["Al"][200.0] / FULL_HEAT - 0.03), g(0.80, 0.50), color=GREY, width=0.6)
    words(c, *g(0.84, 0.45), "Al at 200 K and Si at 298 K", pos="right", size=SMALL)
    words(c, *g(1.98, 0.08), "lead lies farther to the right", pos="left", size=SMALL, color=GREY)
