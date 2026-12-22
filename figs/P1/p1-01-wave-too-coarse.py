"""P1, Chapter 1, fig:ato-wave-too-coarse. One wave of violet light over a row of 1600 copper atoms, and a needle over ten."""

import math

from _p1_01 import COPPER, GOLD, MARK

from chb.figlib import FULL, figure, tint

WAVE, NEAR = 400.0, 0.2556                                # nm
ROW = WAVE / NEAR
assert round(ROW, -2) == 1600
SHOWN = 14


@figure("p1-01-wave-too-coarse", size=(FULL, 2.7), kind="drawing",
        alt="Above, one full wave of violet light, 400 nanometres from crest to crest, over a thin line that has 1600 "
            "copper atoms. A tiny piece of this line is enlarged below: fourteen round atoms in a row, with a gap that a "
            "needle could feel. The wave is flat over them.")
def wave_too_coarse(c):
    w, y0 = 12.6, 4.6
    c.path([(w * k / 120, y0 + 0.75 * math.cos(2 * math.pi * k / 120)) for k in range(121)], color="#6D28D9", width=1.6)
    c.arrow((0, y0 + 1.1), (w, y0 + 1.1), both=True, width=0.9)
    c.text((w / 2, y0 + 1.42), "one wave of violet light: 400 nm")
    c.path([(0, 2.95), (w, 2.95), (w, 3.07), (0, 3.07)], closed=True, fill=COPPER, color=None)
    c.text((w, 2.65), "1600 atoms of copper in a row", pos="left")
    x = 3.0
    d = w / SHOWN * 0.86
    left = (w - SHOWN * d) / 2
    for end in (left, left + SHOWN * d):
        c.segment((x, 2.93), (end, 1.55), color=MARK, width=0.7, dash="dashed")
    c.path([(left, 1.55), (left + SHOWN * d, 1.55)], color="#6D28D9", width=1.6)
    for k in range(SHOWN):
        c.circle((left + (k + 0.5) * d, 0.75), 0.5 * d, fill=tint(COPPER, 0.35), color=COPPER, width=0.8)
    c.text((left + SHOWN * d / 2, 0.0), f"{SHOWN} of them, and the piece of the wave over them")
