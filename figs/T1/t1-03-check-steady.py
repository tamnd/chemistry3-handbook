"""T1, Chapter 3, Section 2, check question. The content of four tanks over one day."""

import math

from _t1 import page, words

from chb.figlib import FULL, figure

H = 1.75
CURVES = {"A": lambda t: 0.55, "B": lambda t: 0.2 + 0.6 * t, "C": lambda t: 0.5 + 0.3 * math.sin(2 * math.pi * t), "D": lambda t: 0.8 if t < 0.45 else 0.3}
back = [k for k, f in CURVES.items() if abs(f(0) - f(1)) < 1e-9]
assert back == ["A", "C"]


@figure("t1-03-check-steady", size=(FULL, H), kind="graph",
        alt="Four small graphs of the content of a tank against the time, from midnight to midnight. A is flat. B rises evenly. C rises, falls below its start and comes back to its start at the end. D is flat, falls suddenly to a lower value and stays there.")
def way(c):
    page(c, FULL, H)
    for k, (name, f) in enumerate(CURVES.items()):
        x, y, w, h = 0.65 + 3.35 * k, 1.1, 2.35, 2.35
        c.path([(x, y), (x + w + 0.25, y)], arrow="->", width=1.0)
        c.path([(x, y), (x, y + h + 0.25)], arrow="->", width=1.0)
        c.path([(x + w * i / 200, y + h * f(i / 200)) for i in range(201)], color="accent", width=2.2)
        words(c, x + 0.35, y + h + 0.45, name)
        words(c, x + w / 2, 0.7, "one day", colour="mutedtext")
        c.segment((x + w, y - 0.08), (x + w, y + 0.08), width=0.8)
    words(c, 6.73, 0.2, "upwards: the content of the tank", colour="mutedtext")
