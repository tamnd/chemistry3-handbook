"""F2, Chapter 10, fig:mel-witness. Four tests for a white solid as cards: a small picture, what each one sees and what it can miss."""

import math

from _f2_04 import PUSH, STEEL, WATER
from _f2_10 import GOOD, tint, tube

from chb.figlib import FULL, figure

CASES = (("mix and melt", GOOD, "same or not", "close relatives"),
         ("a plate", WATER, "a small share", "equal speeds"),
         ("a combustion", PUSH, "shares of the atoms", "how they are joined"),
         ("a spectrum", STEEL, "bonds and groups", "a small share"))


@figure("f2-10-second-witness", size=(FULL, 2.9), kind="map",
        alt="Four cards. Mix and melt, with three tubes, sees same or not and can miss close relatives. A plate, with three lanes of spots, sees a small share "
            "and can miss equal speeds. A combustion, with a flame, sees shares of the atoms and can miss how they are joined. A spectrum, with a line that has "
            "dips, sees bonds and groups and can miss a small share.")
def witness(c):
    w, gap = 5.7, 0.4
    c.view(0, 4 * w + 3 * gap, 0, 10.6)
    for i, (head, colour, sees, misses) in enumerate(CASES):
        x0 = i * (w + gap)
        x = x0 + w / 2
        c.rounded_rect(x0 + 0.04, 0.1, x0 + w - 0.04, 10.5, 0.25, fill="white", color=colour, width=1.2)
        c.rounded_rect(x0 + 0.04, 9.1, x0 + w - 0.04, 10.5, 0.25, fill=tint(colour, 0.82), color=colour, width=1.2)
        c.text((x, 9.8), r"\strut " + head, gap=0)
        c.text((x, 3.3), r"\strut sees", gap=0, size="footnotesize", color=colour)
        c.text((x, 2.55), r"\strut " + sees, gap=0, size="footnotesize")
        c.text((x, 1.45), r"\strut can miss", gap=0, size="footnotesize", color=colour)
        c.text((x, 0.7), r"\strut " + misses, gap=0, size="footnotesize")
    x = w / 2
    for k, what in enumerate(("dry", "dry", "clear")):
        tube(c, x + 1.5 * (k - 1), 4.4, what, seed=40 + k, long=4.0)
    x += w + gap
    c.rounded_rect(x - 1.5, 4.2, x + 1.5, 8.6, 0.05, fill="#F6F6F3", color="ink", width=0.8)
    c.segment((x - 1.5, 4.8), (x + 1.5, 4.8), color=STEEL, width=0.6)
    c.segment((x - 1.5, 8.2), (x + 1.5, 8.2), color=STEEL, width=0.6, dash="dashed")
    for lane, heights in ((-0.9, (6.9,)), (0, (6.9, 5.7)), (0.9, (5.7,))):
        for h in heights:
            c.path([(x + lane + 0.24 * math.cos(t / 10), h + 0.2 * math.sin(t / 10)) for t in range(63)], closed=True, fill=tint(WATER, 0.35), color=WATER, width=0.6)
    x += w + gap
    c.path([(x, 8.5), (x + 0.75, 7.0), (x + 0.95, 5.9), (x + 0.6, 5.0), (x, 4.7), (x - 0.6, 5.0), (x - 0.95, 5.9), (x - 0.6, 6.9), (x - 0.25, 7.4)], closed=True, smooth=True,
           fill=tint(PUSH, 0.55), color=PUSH, width=1.0)
    c.path([(x, 6.7), (x + 0.4, 5.9), (x + 0.25, 5.2), (x, 5.05), (x - 0.25, 5.2), (x - 0.4, 5.9)], closed=True, smooth=True, fill="white", color=PUSH, width=0.6)
    c.segment((x - 1.3, 4.4), (x + 1.3, 4.4), width=1.4)
    x += w + gap
    dips = ((0.7, 1.6, 0.12), (1.9, 3.2, 0.09), (2.6, 1.1, 0.07), (3.2, 2.4, 0.08), (3.7, 1.7, 0.07))
    line = [(x - 2.2 + 4.4 * u / 200, 8.3 - sum(h * math.exp(-(((4.4 * u / 200) - m) / s) ** 2) for m, h, s in dips)) for u in range(201)]
    c.path(line, color=STEEL, width=1.1)
    c.segment((x - 2.2, 4.5), (x + 2.2, 4.5), width=0.8)
    c.segment((x - 2.2, 4.5), (x - 2.2, 8.6), width=0.8)
