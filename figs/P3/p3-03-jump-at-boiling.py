"""P3, Chapter 3, fig:tab-jump. The heat of making one mole of water, below and above the boiling point."""

import numpy as np
from _p3_03 import CP, HEAT, OX, F, H, WORK, page, physics, words

from chb.figlib import FULL, figure

W = 0.95 * FULL
CPW = 75.3                                               # liquid water, J/(mol K)
BOIL = 373.15


def gases(T):
    return H("H2", T) + 0.5 * H("O2", T)


def liquid(T):
    return F["H2O(l)"] + CPW * (T - 298.15) / 1000 - gases(T)


def steam(T):
    return F["H2O(g)"] + H("H2O", T) - gases(T)


@figure("p3-03-jump-at-boiling", size=(W, 3.0), aspect="auto", kind="graph",
        alt="The heat of making water against temperature in degrees Celsius. From 25 to 100 the line climbs from minus 285.8 to minus 283.4. At 100 it jumps to minus "
            "242.6, and then it falls gently to minus 243.8 at 225.")
def jump(c):
    page(c, W, 3.0)
    slope = (liquid(BOIL) - liquid(298.15)) / 75 * 1000
    up = steam(BOIL) - liquid(BOIL)
    assert abs(slope - 32) < 0.6 and abs(up - 41) < 0.4 and CP("H2", 300) > 28
    f = physics.Frame(c, (0, 240), (-295, -230), box=(1.5, 1.1, 12.3, 6.9))
    f.axes("", "", "", "", xticks=(0, 25, 50, 100, 150, 200), yticks=(-290, -280, -270, -260, -250, -240, -230))
    c.path([tuple(f(t, liquid(t + 273.15))) for t in np.linspace(25, 100, 40)], color=WORK, width=2.4)
    c.path([tuple(f(t, steam(t + 273.15))) for t in np.linspace(100, 225, 40)], color=OX, width=2.4)
    c.arrow(tuple(f(100, liquid(BOIL))), tuple(f(100, steam(BOIL))), color=HEAT, width=1.6, dash="dashed")
    words(c, *(f(100, -263) + (0.25, 0.15)), "the heat of boiling,", HEAT, pos="right")
    words(c, *(f(100, -263) + (0.25, -0.35)), f"${up:.0f}$ kJ/mol", HEAT, pos="right")
    words(c, *f(62, -289.5), "liquid water", WORK)
    words(c, *f(165, -238.8), "steam", OX)
    c.text((0.1, 7.3), r"$\Delta H$\strut{} of $\mathrm{H_2 + \frac{1}{2}O_2 \rightarrow H_2O}$ in kJ/mol", color="mutedtext", pos="right", gap=0)
    words(c, 6.9, 0.35, "temperature in °C")
