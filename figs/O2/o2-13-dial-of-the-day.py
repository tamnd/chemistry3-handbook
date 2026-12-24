"""O2, Chapter 13, fig:sug-dial. The specific rotation of glucose at 20 °C against time, from the readings of Isbell and Pigman (1937)."""

import numpy as np
from _o2_13 import ALPHA, BETA, CENTRE, Frame, fit, page, readings, say

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-13-dial-of-the-day", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph of the specific rotation against time in minutes. The points of α-glucose start at 112 and fall. The points of β-glucose start at 18.7 and climb. After 180 minutes both are close to a dotted line at 52.7.")
def dial(c):
    page(c, FULL, H)
    f = Frame(c, (1.0, 1.05, 12.9, 6.3), (0, 190), (0, 120), range(0, 181, 30), range(0, 121, 20), "minutes", "specific rotation")
    c.segment(f(0, 52.7), f(190, 52.7), color=CENTRE, width=1.2, dash="dotted")
    for form, colour, words, place in (("alpha", ALPHA, "α-glucose went in", (22, 104)), ("beta", BETA, "β-glucose went in", (22, 21))):
        end, more, rate, unit = fit(form)
        t = np.linspace(0, 190, 120)
        c.path([tuple(f(a, unit * (end + more * 10 ** (-rate * a)))) for a in t], color=colour, width=1.2)
        for a, r in zip(*readings(form)[:2], strict=True):
            c.circle(f(a, unit * r), 0.085, color=colour, width=0.8, fill="white")
        say(c, *f(*place), words, colour, "right")
    say(c, *f(8, 46.5), "both end at +52.7", CENTRE, "right")
