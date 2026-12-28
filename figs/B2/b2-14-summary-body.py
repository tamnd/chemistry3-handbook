"""B2, Chapter 14, summary body."""

from _b2_14 import CLOSED, ICONS, ORGANS, RIGHT, icon, page, tint, words

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-14-summary-body", size=(FULL, H), kind="story",
        alt="A grid of five organs and four hours. Green arrows into a field show what the organ takes from the blood, and red arrows out of it what it gives. The liver takes glucose after a meal and gives it in the other three hours. The red cells take glucose and give lactate each time.")
def f(c):
    page(c, FULL, H)
    top, left, wide, high = 7.95, 2.0, 2.83, 1.32
    hours = ("after a meal", "on a run", "in the morning", "without insulin")
    grid = {"liver": ((("glucose",), ()), (("lactate",), ("glucose",)), (("fatty", "lactate"), ("glucose", "ketone")), (("fatty", "lactate"), ("glucose", "ketone"))),
            "muscle": ((("glucose",), ()), (("glucose", "fatty"), ("lactate",)), (("fatty", "ketone"), ()), (("fatty", "ketone"), ())),
            "fat tissue": ((("glucose", "fatty"), ()), ((), ("fatty",)), ((), ("fatty",)), ((), ("fatty",))),
            "brain": ((("glucose",), ()), (("glucose",), ()), (("glucose", "ketone"), ()), (("glucose", "ketone"), ())),
            "red cells": ((("glucose",), ("lactate",)),) * 4}
    for k, t in enumerate(hours):
        words(c, left + (k + 0.5) * wide, top + 0.35, t)
    for j, (organ, row) in enumerate(grid.items()):
        y = top - (j + 0.5) * high
        words(c, 0.15, y, organ, ORGANS[organ], pos="right")
        for k, (into, out) in enumerate(row):
            x = left + k * wide
            c.rounded_rect(x + 0.05, y - high / 2 + 0.05, x + wide - 0.05, y + high / 2 - 0.05, 0.08, fill=tint(ORGANS[organ], 0.93), color=ORGANS[organ], width=0.7)
            for group, v, ink in ((into, 0.29, RIGHT), (out, -0.29, CLOSED)):
                if group:
                    a, b = x + 0.2, x + 0.75
                    c.arrow((a, y + v) if v > 0 else (b, y + v), (b, y + v) if v > 0 else (a, y + v), color=ink, width=2.0)
                    for i, n in enumerate(group):
                        icon(c, n, x + 1.28 + 0.92 * i, y + v)
    x = 0.4
    for n, w in (("glucose", 1.75), ("lactate", 1.95), ("fatty", 2.25), ("ketone", 2.75)):
        icon(c, n, x, 0.55)
        words(c, x + 0.45, 0.55, ICONS.get(n, n), pos="right")
        x += w + 0.35
    c.arrow((x - 0.15, 0.55), (x + 0.4, 0.55), color=RIGHT, width=2.0)
    words(c, x + 0.5, 0.55, "takes", pos="right")
    c.arrow((x + 2.15, 0.55), (x + 1.6, 0.55), color=CLOSED, width=2.0)
    words(c, x + 2.25, 0.55, "gives", pos="right")
