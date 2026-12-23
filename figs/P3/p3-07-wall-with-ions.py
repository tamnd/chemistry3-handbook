"""P3, Chapter 7, fig:pot-wall-with-ions. An ion of one positive charge on two sides of a wall, at three voltages."""

import math

from _p3 import page
from _p3_07 import FAR, GIBBS, RT37, STOCK, log_mu, minus, words

from chb.figlib import FULL, figure

COLOURS = "real"
RATIO = 10                                                    # outside over inside
STEP = log_mu(RATIO, RT37)
REST = 1000 * STEP * 1000 / FAR                               # mV
assert round(REST, 1) == 61.5 and round(STEP, 2) == 5.94


@figure("p3-07-wall-with-ions", size=(FULL, 3.1), kind="energy-profile",
        alt="Three pictures of a wall with ten times as much of an ion outside as inside. With the inside at minus 60 mV the level "
            "outside is 11.7 kJ/mol higher. At 0 mV it is 5.9 higher. At plus 61.5 mV both levels are equal.")
def wall(c):
    page(c, FULL, 3.1)
    k = 0.3
    for j, mv in enumerate((-60, 0, REST)):
        x = 0.45 + 4.45 * j
        volt = -FAR * mv / 1e6                                 # out minus in, kJ/mol
        gap = STEP + volt
        y0 = 1.9
        c.path([(x + 1.72, 1.2), (x + 1.98, 1.2), (x + 1.98, 6.5), (x + 1.72, 6.5)], closed=True, color="#8A7650", width=0.7, fill="#EDE4CF")
        c.segment((x, y0), (x + 1.55, y0), color=GIBBS, width=2.4)
        yc, yo = y0 + k * STEP, y0 + k * gap
        c.arrow((x + 2.8, y0), (x + 2.8, yc), color=GIBBS, width=1.5)
        c.segment((x + 2.6, yc), (x + 3.4, yc), color="muted", width=0.6, dash="dotted")
        if abs(volt) > 0.1:
            c.arrow((x + 3.2, yc), (x + 3.2, yo), color=STOCK, width=1.5)
            c.text((x + 3.2, (yc + yo) / 2), minus(volt, 1), pos="right", color=STOCK, gap=3)
        c.text((x + 2.8, (y0 + yc) / 2), f"{STEP:.1f}", pos="right" if volt >= -0.1 else "left", color=GIBBS, gap=3)
        c.segment((x + 2.15, yo), (x + 3.8, yo), color=GIBBS, width=2.4)
        words(c, (x + 0.77, 0.85), "inside", size="footnotesize")
        words(c, (x + 2.93, 0.85), "outside", size="footnotesize")
        t = "0 mV" if mv == 0 else f"{'+' if mv > 0 else '−'}{abs(mv):.{1 if mv > 0 else 0}f} mV"
        words(c, (x + 1.85, 7.1), "inside at " + t)
        words(c, (x + 1.85, 0.3), "equal: it rests" if abs(gap) < 1e-6 else f"gap {gap:.1f} kJ/mol", color=GIBBS)
    assert math.isclose(gap, 0, abs_tol=1e-9)
