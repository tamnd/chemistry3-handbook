"""B1, Chapter 11, fig:lip-stiff. A sketch: the order of the tails against temperature, for one lipid and for a mixture with cholesterol."""

import math

import numpy as np
from _b1 import page
from _b1_11 import COLD, EDGE, GREY, Frame, lipid, say
from chb.figlib import FULL, figure

H = 2.85


@figure("b1-11-stiff-in-the-cold", size=(FULL, H), kind="graph",
        alt="The order of the tails against temperature from 0 to 80 °C, without numbers on the upright scale. The curve of a sheet of one lipid stays high, falls suddenly at 41 °C and stays low. The curve of a mixed sheet with cholesterol falls slowly and has no jump. Left four signs with straight tails that stand close, right four signs with wavy tails and more room.")
def f(c):
    page(c, FULL, H)
    g = Frame(c, (3.0, 1.3, 10.4, 6.4), (0, 80), (0, 1), (0, 20, 41, 60, 80), (), "temperature, °C", "order of the tails")
    xs = list(np.linspace(0, 80, 401))
    c.segment(g(41, 0), g(41, 1), color=GREY, width=0.8, dash="dashed")
    g.curve(c, xs, lambda t: 0.9 - 0.06 * t / 80 - 0.6 / (1 + math.exp(-(t - 41) / 0.6)), COLD, 2.0)
    g.curve(c, xs, lambda t: 0.72 - 0.28 * t / 80 - 0.03 * math.sin(t / 80 * math.pi), EDGE, 2.0)
    say(c, *g(3, 0.955), "one lipid", COLD, "right")
    say(c, *g(47, 0.68), "with cholesterol", EDGE, "right")
    say(c, *g(12, 0.45), "stiff", GREY)
    say(c, *g(70, 0.1), "fluid", GREY)
    for k in range(4):
        lipid(c, (0.5 + 0.43 * k, 5.3), -90, length=1.75, r=0.18, soft=0.0, seed=k, width=1.4)
        lipid(c, (11.2 + 0.56 * k, 3.6 + 0.05 * (-1) ** k), -90, length=1.35, r=0.18, soft=0.12, seed=k + 6, width=1.4)
