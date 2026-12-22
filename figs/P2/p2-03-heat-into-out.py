"""P2, Chapter 3, fig:hea-heat-into-out. The sign of q: heat into the system is plus, heat out of it is minus."""

from _p2_03 import HEAT_IN, HEAT_OUT, SYSTEM

from chb.figlib import WIDE, figure, tint


@figure("p2-03-heat-into-out", size=(WIDE, 2.0), kind="drawing",
        alt="Two boxes with a dashed border. In the first, arrows of heat go into the system and its energy goes up: q is "
            "more than zero, endothermic, as when ice melts. In the second, arrows of heat go out and its energy goes "
            "down: q is less than zero, exothermic, as when a candle burns.")
def heat_into_out(c):
    for x, colour, into, sign, name, cases in ((0, HEAT_IN, True, "q > 0", "endothermic", "ice melts, a towel dries"),
                                               (8.2, HEAT_OUT, False, "q < 0", "exothermic", "water freezes, wax burns")):
        c.rounded_rect(x + 1.6, 0.6, x + 5.4, 3.6, 0.25, color=SYSTEM, width=1.6, dash="dashed", fill=tint(SYSTEM, 0.86))
        for y in (1.35, 2.85):
            for far, near in ((x + 0.1, x + 2.35), (x + 6.9, x + 4.65)):
                c.arrow((far, y) if into else (near, y), (near, y) if into else (far, y), color=colour, width=1.8)
        lo, hi = 0.95, 2.4
        c.arrow((x + 3.5, lo if into else hi), (x + 3.5, hi if into else lo), color=SYSTEM, width=1.4)
        c.text((x + 3.5, 2.9), "energy", color=SYSTEM)
        c.text((x + 3.5, 3.95), "system", color=SYSTEM)
        c.label((x + 3.5, 5.6), sign, pos="center", size="normalsize", color=colour)
        c.text((x + 3.5, 4.85), name, color=colour)
        c.text((x + 3.5, 0.0), cases)
