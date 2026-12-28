"""P8, Chapter 11, fig:dlv-force-curve. The computed force between two balls of silica in 1 mmol/L"""

import math

from _p8_11 import BACK, BLUE, EPS, GRAIN, ORANGE, Paper, debye, dot, page, pull, push, tint, words

from chb.figlib import figure


@figure("p8-11-force-curve", size=(5.3, 3.1), kind="graph", aspect="auto",
     alt="A graph of the force in nanonewtons against the gap from 0 to 40 nanometres. The push falls off slowly from about 2.2 at 1 nanometre to 0.1 at 30. The pull is minus 0.33 at 1 nanometre and nearly zero from 5 nanometres on. The sum lies a little below the push. A grey band round zero shows what the instrument cannot tell from zero.")
def force_curve(c):
    page(c, 5.3, 3.1)
    RADIUS, HAM, SKIN, L = 2.0e-6, 2.0e-21, 0.052, debye(0.001)
    up = lambda h: 2 * math.pi * EPS / (L * 1e-9) * RADIUS * SKIN ** 2 * math.exp(-h / L) * 1e9
    down = lambda h: -HAM * RADIUS / (12 * (h * 1e-9) ** 2) * 1e9
    assert [round(up(h), 2) for h in (1, 2, 3, 5, 10, 20, 30)] == [2.21, 1.99, 1.80, 1.46, 0.87, 0.31, 0.11] and round(down(1), 3) == -0.333
    p = Paper(c, (1.4, 13.0), (1.25, 7.1), (0, 40), (-1, 2.5))
    c.polygon([p.at(0, -0.04), p.at(40, -0.04), p.at(40, 0.04), p.at(0, 0.04)], fill=tint(GRAIN, 0.55), color=None, width=0, layer=BACK)
    p.bottom([0, 10, 20, 30, 40], "gap in nm", grid=True)
    p.left([-1, 0, 1, 2], "force in nN", grid=True)
    p.curve(up, 0, 40, 200, color=ORANGE, width=1.8, dash="dashed")
    p.curve(down, 0.3, 40, 900, color=BLUE, width=1.8, dash="dash dot")
    p.curve(lambda h: up(h) + down(h), 0.3, 40, 900, color="ink", width=2.4)
    words(c, *p.at(5.2, 1.85), "push of the clouds", colour=ORANGE, pos="right")
    words(c, *p.at(1.6, -0.45), "pull of the bodies", colour=BLUE, pos="right")
    c.segment(p.at(12.6, 1.1), p.at(10.2, up(10.2) + 0.03), color="mutedtext", width=0.7)
    words(c, *p.at(12.9, 1.15), "sum of both", pos="right")
    words(c, *p.at(39.5, -0.25), "grey: no difference from zero", size="small", colour="mutedtext", pos="left")
