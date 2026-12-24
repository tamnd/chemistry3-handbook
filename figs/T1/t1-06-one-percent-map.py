"""T1, Chapter 6, Section 2. The lowest pressure at which pV/(nRT) is one percent away from 1, for four gases. Found by an own
program in the isotherms of the NIST Chemistry WebBook (see refs/nistgasesz2026.yaml), between the points of the table by a straight line."""

import math

from _t1 import page
from _t1_06 import GREY, WARM, WATER, plot, words

from chb.figlib import FULL, figure

H = 3.5
T = (-50, -25, 0, 25, 50, 100, 150, 200, 300)
BAR = {"nitrogen": (7.41, 12.77, 26.3, 117.96, 77.4, 39.47, 29.02, 25.29, 23.3), "methane": (2.2, 3.08, 4.25, 5.8, 7.93, 15.32, 36.29, None, 60.59),
       "carbon dioxide": (0.77, 1.09, 1.5, 2.0, 2.62, 4.29, 6.82, 10.74, 29.64), "hydrogen": (14.92, 15.46, 16.17, 16.99, 17.89, 19.85, 21.96, 24.18, 28.88)}
INK = {"nitrogen": WATER, "methane": WARM, "carbon dioxide": GREY, "hydrogen": "#6D28D9"}


@figure("t1-06-one-percent-map", size=(FULL, H), kind="graph",
        alt="A map with the temperature from minus 50 to 150 degrees Celsius and the pressure from 0.5 to 200 bar, each step up ten times as large. Four lines show where the simple law is wrong by one percent. For carbon dioxide the line rises from 0.8 to 7 bar, for methane from 2 to 36 bar, for hydrogen it lies near 15 to 22 bar, and for nitrogen it rises from 7 bar to more than 100 bar at 25 degrees and falls again. Below all lines, at the pressure of a room, the simple law is good.")
def way(c):
    page(c, FULL, H)
    lo, hi = math.log10(0.5), math.log10(200)
    at0 = plot(c, (1.5, 1.45, 12.4, 7.9), (-50, 150), (lo, hi), (-50, 0, 50, 100, 150), (0, 1, 2), "temperature, °C", "whole pressure, bar", True,
               ytick=lambda v: str(10 ** v), tick=lambda t: f"${t}$")
    at = lambda t, p: at0(t, math.log10(p))
    for p in (0.5, 0.6, 0.7, 0.8, 0.9, 2, 3, 4, 5, 6, 7, 8, 9, 20, 30, 40, 50, 60, 70, 80, 90, 200):
        q = at(-50, p)
        c.segment((q[0] - 0.05, q[1]), q, width=0.6)
    c.path([at(-50, 0.5), at(150, 0.5), *(at(t, p) for t, p in zip(T[6::-1], BAR["carbon dioxide"][6::-1], strict=True))], closed=True, color=None,
           fill="#E8F1E4", layer=0)
    for gas, row in BAR.items():
        c.curve([at(t, p) for t, p in zip(T[:7], row[:7], strict=True)], color=INK[gas], width=1.8)
        for t, p in zip(T[:7], row[:7], strict=True):
            c.circle(at(t, p), 0.055, color=INK[gas], fill=INK[gas], width=0.5)
    words(c, *at(-18, 34), "nitrogen", pos="left", colour=INK["nitrogen"])
    words(c, *at(92, 25.5), "hydrogen", colour=INK["hydrogen"])
    words(c, *at(72, 8.0), "methane", pos="right", colour=WARM)
    words(c, *at(78, 2.5), "carbon dioxide", pos="right", colour="mutedtext")
    c.segment(at(-50, 1), at(150, 1), color="ink", width=1.0, dash="dashed")
    words(c, *at(148, 0.8), "the pressure of a room", pos="left", colour="ink")
    words(c, *at(20, 0.62), "here all four are good to one percent", pos="center", colour="ink")
