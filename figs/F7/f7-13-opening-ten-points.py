"""F7, Chapter 13, fig:wlp-opening. The bright points that the corners of a tiling of Penrose throw on a screen, computed, and the line of the notebook."""

import math

from _f7_13 import page, penrose, spots

from chb.figlib import FULL, figure


@figure("f7-13-opening-ten-points", size=(FULL, 3.3), kind="drawing",
        alt="On the left bright points on a dark screen. They stand in rings of ten round one point in the middle, strong and weak ones. On the right a page of a notebook with the words 10 Fold and three question marks.")
def f(c):
    page(c, FULL, 3.3)
    c.rounded_rect(0.1, 0.1, 8.3, 8.28, 0.2, color=None, fill="#0B1220")
    corners = [p for p in penrose(6)[1] if math.hypot(*p) < 14]
    seen = spots(corners, 2.45, 0.02)
    for (x, y), s in seen:
        if math.hypot(x, y) < 2.4:
            c.circle((4.2 + 1.65 * x, 4.19 + 1.65 * y), 0.025 + 0.17 * math.sqrt(s), color=None, fill="#FDE68A" if s > 0.1 else "#E5E7EB")
    strong = [math.hypot(*p) for p, s in seen if 0.5 < s < 0.9]
    assert len(strong) % 10 == 0 and strong and max(strong) - min(strong) < 0.02
    c.rounded_rect(8.9, 1.6, 13.3, 6.8, 0.1, color="muted", fill="#FFFDF5", width=0.9)
    for k in range(7):
        c.segment((9.1, 2.2 + 0.66 * k), (13.1, 2.2 + 0.66 * k), color="light", width=0.7)
    c.text((11.1, 5.83), "8 April 1982", size="small", color="mutedtext")
    c.text((11.1, 4.51), "10 Fold???", size="large")
    c.text((11.1, 1.15), "one line in a notebook", size="small", color="mutedtext")
