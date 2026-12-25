"""M1, Chapter 7: measured against heat."""

import math

import numpy as np
from _m1_07 import ONE, TWO, dot, graph, line_fit, page, runs, words

from chb.figlib import FULL, figure


H = 2.6


@figure("m1-07-measured-against-heat", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs from 50 to 90 degrees Celsius with circles for styrene and squares for methyl methacrylate. Left: the constant of the speed "
            "climbs by about ten to thirty times. Right: the mean length falls, from about 100 to about 8 for methyl methacrylate and from 29 to about 5 for styrene.")
def heat(c):
    page(c, FULL, H)
    low = {"speed": (-5.7, -3.2), "length": (0.4, 2.2)}
    left = graph(c, (47, 93), low["speed"], (1.35, 1.15, 6.3, 5.4), (50, 60, 70, 80, 90), (-5, -4), "temperature in °C", r"constant of the speed in s$^{-1}$, measured",
                 yl=["$10^{-5}$", "$10^{-4}$"])
    right = graph(c, (47, 93), low["length"], (8.3, 1.15, 13.25, 5.4), (50, 60, 70, 80, 90), (1, 2), "temperature in °C", "mean length in units, computed", yl=["10", "100"])
    for monomer, kind, ink, dash in (("ST", "circle", ONE, "solid"), ("MMA", "square", TWO, "dashed")):
        rows = runs(monomer)
        for f, j in ((left, 1), (right, 2)):
            a, b = line_fit([(1 / (r[0] + 273.15), math.log10(r[j])) for r in rows])
            c.path([f(t, a / (t + 273.15) + b) for t in np.linspace(49, 91, 40)], color=ink, width=1.3, dash=dash)
            for r in rows:
                dot(c, f(r[0], math.log10(r[j])), kind if j == 1 else {"circle": "open", "square": "open square"}[kind], ink, 0.075)
    words(c, *left(64, -4.05), "methyl methacrylate", TWO, "left")
    words(c, *left(70, -5.05), "styrene", ONE, "right")
    words(c, *right(65, 1.95), "methyl methacrylate", TWO, "right")
    words(c, *right(53, 1.1), "styrene", ONE, "right")
