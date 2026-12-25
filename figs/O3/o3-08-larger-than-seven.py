"""O3, Chapter 8, fig:kie-larger. Hydrogen atoms and alkanes between 90 and 190 degrees, against the law, on a scale of factors."""

import math

import numpy as np
from _o3_08 import HEAVY, R, dot, figure, graph, largest, page, say
W, H = 4.77, 2.95
LOW, HIGH, HALF = 9.0, 9.7, 0.48                            # the two ends of the difference of the climbs in kJ/mol, and the factor in front


def tunnelling(t, d):
    return HALF * math.exp(d / (R * (t + 273.15)))


def place(t):
    return -1000 / (t + 273.15)


@figure("o3-08-larger-than-seven", size=(W, H), aspect="auto", kind="graph",
        alt="A graph with the effect on a scale of factors against the temperature from 90 to 190 degrees Celsius. The measured line falls from "
            "about 10.6 to 5.4. The line of the law lies lower and is less steep, from 4.9 to 3.5.")
def above_seven(c):
    page(c, W, H)
    lg = math.log
    ticks = [2, 3, 4, 6, 8, 10, 14]
    f = graph(c, (1.0, 1.1, 11.6, 6.6), (place(85), place(195)), (lg(2), lg(16)), "temperature in °C", "$k_\\mathrm{H}/k_\\mathrm{D}$",
              [place(t) for t in (90, 110, 130, 150, 170, 190)], [lg(v) for v in ticks], xl=[f"${t}$" for t in (90, 110, 130, 150, 170, 190)],
              yl=[f"${v}$" for v in ticks])
    ts = np.linspace(90, 190, 40)
    c.path([tuple(f(place(t), lg(tunnelling(t, (LOW + HIGH) / 2)))) for t in ts], color=HEAVY, width=1.6)
    c.path([tuple(f(place(t), lg(largest(2900, 2100, t)))) for t in ts], color="accent", width=1.4, dash="dashed")
    for t, pos in ((90, "above right"), (190, "above")):
        dot(c, f, place(t), lg(tunnelling(t, (LOW + HIGH) / 2)), f"${tunnelling(t, (LOW + HIGH) / 2):.1f}$", pos, HEAVY)
        dot(c, f, place(t), lg(largest(2900, 2100, t)), f"${largest(2900, 2100, t):.1f}$", "below right" if t == 90 else "below", "accent", hollow=True)
    p = f(place(135), lg(8.6))
    say(c, p[0], p[1], "measured", HEAVY, "right")
    p = f(place(135), lg(3.4))
    say(c, p[0], p[1], "the law", "accent", "left")
