"""F1, Chapter 6, fig:var-gas-three-views. One gas, two changes: warmer at the same volume, larger at the same temperature."""

import math

from _f1_06 import HOLD_T, HOLD_V, SLOPE_T, SLOPE_V, p

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

GAS = "#8FB8D6"
STATES = ((1.75, 400, 20, HOLD_V), (5.0, 300, 20, "ink"), (8.25, 300, 30, HOLD_T))       # the middle on the page, K, L, colour
assert [round(p(t, v), 2) for _, t, v, _ in STATES] == [1.66, 1.25, 0.83]
FAST = math.sqrt(400 / 300)                            # the speeds go as the root of the temperature
ATOMS = ((-0.75, 0.12, 40), (0.75, 0.10, 125), (0.80, 0.62, 205), (-0.75, 0.88, 330))


def high(v):
    return 0.155 * v


@figure("f1-06-gas-three-views", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of a gas under a piston. The state in the middle has 300 kelvin, 20 litres and 1.25 bar. To the left the "
            "piston stays and the gas is at 400 kelvin: its particles are faster, and the pressure is 1.66 bar. To the right the "
            "temperature stays and the gas has 30 litres: its particles are as fast as before and farther from the walls, and the "
            "pressure is 0.83 bar. The symbols give the two slopes at the middle state, 4.16 millibar per kelvin and minus 62.4 "
            "millibar per litre.")
def gas_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    for panel in (see, do):
        for x, t, v, color in STATES:
            y, h, w = 1.9, high(v), 1.12
            panel.polygon([(x - w, y), (x + w, y), (x + w, y + h), (x - w, y + h)], fill=tint(GAS, 0.6) if panel is see else "white", color="none", width=0)
            panel.path([(x - w, 7.4), (x - w, y), (x + w, y), (x + w, 7.4)], width=1.0)
            panel.polygon([(x - w + 0.03, y + h), (x + w - 0.03, y + h), (x + w - 0.03, y + h + 0.3), (x - w + 0.03, y + h + 0.3)], fill="muted", color="ink", width=0.6)
            if panel is see:
                panel.text((x, 1.05), f"{t} K", pos="center", color=color, size="footnotesize")
                panel.text((x, y + h / 2), f"{v} L", pos="center", size="footnotesize")
                panel.text((x, 8.1), f"{p(t, v):.2f} bar", pos="center", color=color, size="footnotesize")
            else:
                for a, b, turn in ATOMS:
                    q, r = (x + a, y + b * (h - 0.35) + 0.12), 1.05 * (FAST if t > 300 else 1)
                    k = math.radians(turn)
                    panel.arrow(q, (q[0] + r * math.cos(k), q[1] + r * math.sin(k)), color=color, width=0.8)
                    panel.circle(q, 0.17, fill=tint(GAS, 0.1), color="ink", width=0.6)
    for x, words in ((1.75, "faster"), (5.0, "start"), (8.25, "larger")):
        do.text((x, 1.05), words, pos="center", size="footnotesize")
    symbols.label((5, 6.3), rf"\left(\frac{{\partial p}}{{\partial T}}\right)_{{\!V}} = {SLOPE_T:.2f}\ \frac{{\mathrm{{mbar}}}}{{\mathrm{{K}}}}", pos="center", color=HOLD_V)
    symbols.label((5, 2.7), rf"\left(\frac{{\partial p}}{{\partial V}}\right)_{{\!T}} = {SLOPE_V:.1f}\ \frac{{\mathrm{{mbar}}}}{{\mathrm{{L}}}}", pos="center", color=HOLD_T)
