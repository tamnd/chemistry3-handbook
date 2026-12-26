"""A3, Chapter 7, fig:ift-ask. Multiply the sum by one wave, place for place, and add."""

import numpy as np
from _a3_07 import ONE, THREE, TWO, curve, frame, line, page, panel, say, tint
from chb.figlib import FULL, figure


@figure("a3-07-ask-for-one-colour", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="On the left the sum with its eight values 3, 0.71, 0, minus 0.71, minus 3, minus 0.71, 0 and 0.71. On the right it is multiplied by three waves. With one wave all products are positive and add up to 8. "
            "With two waves they cancel to 0. With three waves they add up to 4.")
def ask_for_one_colour(c):
    page(c, FULL, 3.5)
    t = np.arange(8) / 8
    y = 2 * np.cos(2 * np.pi * t) + np.cos(6 * np.pi * t)
    panel(c, 0.1, 2.3, 4.1, 6.6)
    say(c, 2.1, 7.0, "the sum")
    g = frame(c, (0, 1), (-3.2, 3.2), (0.4, 2.7, 3.8, 6.2))
    line(c, g, 0, 0, 1, 0)
    curve(c, g, lambda s: 2 * np.cos(2 * np.pi * s) + np.cos(6 * np.pi * s), "muted", 1.0)
    for a, b in zip(t, y, strict=True):
        c.circle(tuple(g(a, b)), 0.1, fill="ink", color="ink")
    say(c, 2.1, 1.75, "eight readings", small=True, hue="muted")
    say(c, 6.0, 8.3, "times a wave", hue="muted")
    say(c, 9.6, 8.3, "gives", hue="muted")
    say(c, 12.45, 8.3, "added up", hue="muted")
    for k, hue in ((1, ONE), (2, TWO), (3, THREE)):
        mid = 9.3 - 2.5 * k
        c.arrow((4.25, 4.45 + 0.35 * (2 - k)), (4.75, mid), color="muted", width=0.9)
        g = frame(c, (0, 1), (-1, 1), (5.0, mid - 0.6, 7.2, mid + 0.6))
        line(c, g, 0, 0, 1, 0)
        curve(c, g, lambda s, m=k: np.cos(2 * np.pi * m * s), hue, 1.4)
        w = np.cos(2 * np.pi * k * t)
        for a, b in zip(t, w, strict=True):
            c.circle(tuple(g(a, b)), 0.07, fill=hue, color=hue)
        g = frame(c, (-0.5, 7.5), (-3.2, 3.2), (7.9, mid - 1.0, 11.3, mid + 1.0))
        line(c, g, -0.5, 0, 7.5, 0, hue="ink")
        for a, b in enumerate(y * w):
            if abs(b) > 1e-9:
                c.polygon([tuple(g(a - 0.32, 0)), tuple(g(a + 0.32, 0)), tuple(g(a + 0.32, b)), tuple(g(a - 0.32, b))], fill=tint(hue, 0.35 if b > 0 else 0.85), color=hue, width=0.9)
        say(c, 12.45, mid, f"{round(float((y * w).sum())) + 0:d}", bold=True, hue=hue)
