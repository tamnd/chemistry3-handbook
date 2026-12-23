"""P3, Chapter 7, fig:pot-downhill-to-equal. Oxygen between a litre of air and a litre of water: concentrations and prices."""

import math

from _p3 import page
from _p3_07 import GIBBS, GREY, MATTER, RT, WATER, broad, lines, minus, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
START = 0.21 * 100000 / (8.314462618 * 298.15) / 1000 * 1000    # mmol of oxygen in 1 L of air at 0.21 bar
DG_AQ = 16.4                                                  # kJ/mol, Gibbs energy of formation of O2(aq), thermo/nbs270.yaml


def air(c):
    """mu in the air against pure oxygen at 1 bar; c in mmol/L."""
    return RT * math.log(c * 8.314462618 * 298.15 / 100000)


def water(c):
    return DG_AQ + RT * math.log(c / 1000)


RATIO = 1 / (1000 * math.exp(-DG_AQ / RT) / (100000 / (8.314462618 * 298.15)))
END_W = START / (1 + RATIO)
END_A = START - END_W
assert round(START, 2) == 8.47 and round(RATIO) == 30 and abs(air(END_A) - water(END_W)) < 1e-9
assert round(1000 * math.exp(-DG_AQ / RT) * 0.21, 2) == 0.28
CASES = ((0.05, "at first"), (END_W, "at the end"))


@figure("p3-07-downhill-to-equal", size=(FULL, 3.1), kind="energy-profile",
        alt="Four panels. Above, the start: the air has 8.4 mmol/L of oxygen, the water 0.05. The chemical potential is minus "
            "3.9 kJ/mol in the air and minus 8.2 in the water, so oxygen goes into the water. Below, the end: 8.2 and 0.27 "
            "mmol/L, still very unequal, and both chemical potentials are minus 3.9 kJ/mol.")
def downhill(c):
    page(c, FULL, 3.1)
    words(c, (4.3, 7.55), "oxygen in one litre", color="mutedtext")
    words(c, (10.4, 7.55), "its chemical potential, kJ/mol", color="mutedtext")
    for k, (w, t) in enumerate(CASES):
        y, a = 4.35 - 3.75 * k, START - w
        lines(c, (0.85, y + 1.5), t.split(" ", 1))
        for x, v, name, col in ((3.2, a, "air", GREY), (5.4, w, "water", WATER)):
            h = 2.3 * v / 8.5
            c.polygon([(x - 0.6, y), (x + 0.6, y), (x + 0.6, y + h), (x - 0.6, y + h)], fill=tint(col, 0.5), color=col, width=0.8)
            c.text((x, y + h), f"{v:.1f}" if v > 1 else f"{v:.2f}", pos="above", gap=2)
            words(c, (x, y - 0.3), name)
        c.segment((2.2, y), (6.4, y), width=0.9)
        c.segment((7.1, y - 0.4), (7.1, y + 2.8), color="light", width=0.8)
        z = [y + 2.55 + (m + 3.6) * 0.48 for m in (air(a), water(w))]
        for x, v, m in ((8.8, z[0], air(a)), (12.0, z[1], water(w))):
            c.segment((x - 0.75, v), (x + 0.75, v), color=GIBBS, width=2.2)
            c.text((x, v), minus(m), pos="below", gap=3)
        if k == 0:
            broad(c, (9.75, z[0] - 0.1), (11.1, z[1] + 0.15), 0.1, MATTER)
            words(c, (10.75, z[0] - 0.55), "oxygen", pos="right", color=MATTER, gap=0)
        else:
            c.segment((9.55, z[0]), (11.25, z[0]), color="muted", width=0.6, dash="dashed")
            words(c, (10.4, z[0]), "equal", pos="above", color="mutedtext", gap=2)
        for x, name in ((8.8, "air"), (12.0, "water")):
            words(c, (x, y - 0.3), name)
