"""P2, Chapter 4, fig:why-entropy-steps. The entropy of a mole of water from 0 K to 400 K."""

import math

from _p2_04 import CP_STEAM, CP_WATER, S_KEPT, S_MELT, T0, TABLE, WATER, ZERO_C, s_ice

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

BOIL = 373.15


def liquid(t):
    return TABLE["H2O(l)"]["S"] + CP_WATER * math.log(t / T0)


def steam(t):
    return TABLE["H2O(g)"]["S"] + CP_STEAM * math.log(t / T0)


JUMP = steam(BOIL) - liquid(BOIL)
assert abs(S_KEPT + s_ice(ZERO_C) + S_MELT - liquid(ZERO_C)) < 0.05
assert f"{JUMP:.0f}" == "110" and f"{JUMP / S_MELT:.1f}" == "5.0"


@figure("p2-04-entropy-steps", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="The entropy of one mole of water against the temperature. For ice it rises from 3.4 at 0 kelvin to 41 at 273 kelvin. "
            "There it jumps by 22 joules per mole and kelvin. The liquid rises to 87 at 373 kelvin, and there the entropy jumps by 110 "
            "to 196 for the vapour.")
def entropy_steps(c):
    pl.plot_frame(c, 0, 410, 0, 215, x="T", y="S", xunit="K", yunit="J/(mol\\,K)", xticks=(0, 100, 200, 273, 373),
                  yticks=(0, 50, 100, 150, 200))
    c.path([(t, S_KEPT + s_ice(t)) for t in (*range(273), ZERO_C)], color=WATER, width=1.5)
    c.path([(t, liquid(t)) for t in (ZERO_C, *range(274, 374), BOIL)], color=WATER, width=1.5)
    c.path([(t, steam(t)) for t in (BOIL, 380, 390, 400)], color=WATER, width=1.5)
    c.path([(ZERO_C, S_KEPT + s_ice(ZERO_C)), (ZERO_C, liquid(ZERO_C))], color="accent", width=1.5)
    c.path([(BOIL, liquid(BOIL)), (BOIL, steam(BOIL))], color="accent", width=1.5)
    c.text((130, S_KEPT + s_ice(130) + 3), "ice", pos="above left", color=WATER)
    c.text((335, liquid(335) - 4), "liquid", pos="below right", color=WATER)
    c.text((BOIL - 4, steam(BOIL) + 2), "vapour", pos="left", color=WATER)
    c.text((ZERO_C - 4, 56), "melting: +22", pos="above left", color="accent")
    c.text((BOIL - 5, 140), "boiling: +110", pos="left", color="accent")
