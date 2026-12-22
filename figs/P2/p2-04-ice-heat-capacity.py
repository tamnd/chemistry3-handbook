"""P2, Chapter 4, fig:why-ice-heat-capacity. The heat capacity of ice from 0 K to the melting point, and of water."""

from _p2_04 import CP_WATER, WATER, ZERO_C, cp_ice

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


@figure("p2-04-ice-heat-capacity", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The heat capacity of ice against the temperature. It starts at zero at 0 kelvin, rises to 16 at 100 kelvin and to 38 "
            "joules per mole and kelvin at the melting point. There it jumps to 75, the value of liquid water. The part "
            "below 15 kelvin is dashed.")
def ice_heat_capacity(c):
    pl.plot_frame(c, 0, 320, 0, 85, x="T", y="C_{p,\\mathrm{m}}", xunit="K", yunit="J/(mol\\,K)", xticks=(0, 100, 200, 273),
                  xticklabels=("0", "100", "200", "273"), yticks=(0, 20, 40, 60, 80))
    c.path([(t, cp_ice(t)) for t in range(15, 274)], color=WATER, width=1.4)
    c.path([(t, cp_ice(t)) for t in range(16)], color=WATER, width=1.4, dash="dashed")
    c.helper((ZERO_C, 0), (ZERO_C, CP_WATER))
    c.path([(ZERO_C, CP_WATER), (315, CP_WATER)], color=WATER, width=1.4)
    for t in (*range(20, 280, 10), ZERO_C):
        c.point((t, cp_ice(t)), color=WATER, r=1.6)
    c.text((150, cp_ice(150) + 2), "ice", pos="above left", color=WATER)
    c.text((ZERO_C - 4, CP_WATER), "liquid water", pos="left", color=WATER)
    c.segment((15, 0), (15, 9), color="muted", width=0.7)
    c.text((15, 9), "15 K", pos="above", color="muted")
