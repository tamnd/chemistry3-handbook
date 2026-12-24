"""O2, Chapter 6, fig:alp-racemate. The shares of (R) and (S) and their difference over time, for k = 0.010 per minute."""

import math

import numpy as np
from _o2 import OUT, page
from _o2_01 import say
from _o2_06 import ENOL_INK, axis

from chb.figlib import FULL, figure

H, K = 2.7, 0.010


@figure("o2-06-racemate-in-time", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three curves over 0 to 400 minutes. The blue share of R falls from 1 to 0.5. The brown share of S rises from 0 to 0.5. The grey dashed difference falls from 1 to 0. Dots at 69 minutes: 0.75, 0.25 and 0.50.")
def time(c):
    page(c, FULL, H)
    x = lambda t: 1.4 + t * 0.0275
    y = lambda s: 1.2 + 5.0 * s
    axis(c, x(0), x(400), y(0), range(0, 401, 100), x)
    c.segment((x(0), y(0)), (x(0), y(1)), color="ink", width=0.8)
    for k in range(5):
        c.segment((x(0), y(k / 4)), (x(0) - 0.11, y(k / 4)), color="ink", width=0.7)
        say(c, x(0) - 0.2, y(k / 4), f"{k / 4:.2f}", "mutedtext", "left")
    c.segment((x(0), y(0.5)), (x(400), y(0.5)), color="light", width=0.7)
    t = np.linspace(0, 400, 160)
    half = math.log(2) / K
    c.segment((x(half), y(0)), (x(half), y(0.75)), color="light", width=0.8, dash="dashed")
    for f, colour, dash in ((lambda e: (1 + e) / 2, ENOL_INK, "solid"), (lambda e: (1 - e) / 2, OUT, "solid"), (lambda e: e, "#6B7280", "dashed")):
        c.path([(x(v), y(f(math.exp(-K * v)))) for v in t], color=colour, width=1.5, dash=dash)
        c.circle((x(half), y(f(0.5))), 0.09, color="ink", width=0.6, fill=colour)
    say(c, x(105), y(0.79), r"share of \textit{R}", ENOL_INK, "right")
    say(c, x(215), y(0.375), r"share of \textit{S}", OUT, "right")
    say(c, x(260), y(0.17), "difference", "#6B7280", "right")
    say(c, x(half) + 0.15, y(0.06), f"{half:.0f} min", "mutedtext", "right")
    say(c, x(200), 0.3, "time in minutes", "mutedtext")
