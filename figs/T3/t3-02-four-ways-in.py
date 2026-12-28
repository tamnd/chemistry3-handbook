"""T3, Chapter 2, fig:hzx-four-ways-in. A person with four doors and what takes each of them."""

from _t3 import FILL, GONE, GREY, MAIN, MARK, MASS, page, tint, words
from chb.figlib import FULL, figure


@figure("t3-02-four-ways-in", size=(FULL, 3.0), kind="drawing",
        alt="The upper part of a person in the middle. Four lines go from the body to words. To the breath: vapour and fine dust. "
            "To the eye: splashes, vapour, dust. To the mouth: what sits on the fingers. To the skin: liquids that do not fly, on "
            "hands and tools.")
def views(c):
    page(c, FULL, 3.0)
    x = 6.73
    c.circle((x, 5.3), 1.15, fill="#FFFFFF", color="ink", width=1.6, layer=FILL)
    c.path([(x - 0.4, 4.22), (x - 0.4, 3.75), (x - 2.0, 3.2), (x - 2.35, 0.6)], color="ink", width=1.6)
    c.path([(x + 0.4, 4.22), (x + 0.4, 3.75), (x + 2.0, 3.2), (x + 2.35, 0.6)], color="ink", width=1.6)
    c.path([(x - 1.45, 2.4), (x - 1.45, 0.6)], color="ink", width=1.3)
    c.path([(x + 1.45, 2.4), (x + 1.45, 0.6)], color="ink", width=1.3)
    for s in (1, -1):
        c.circle((x + s * 0.42, 5.55), 0.13, fill="ink", color="ink", layer=MAIN)
    c.path([(x, 5.45), (x + 0.14, 5.0), (x - 0.05, 5.0)], color="ink", width=1.2)
    c.segment((x - 0.4, 4.65), (x + 0.4, 4.65), color="ink", width=1.8)
    c.path([(x, 4.0), (x, 2.75)], color=GONE, width=1.4)
    for s in (1, -1):
        c.path([(x, 2.75), (x + s * 0.4, 2.4)], color=GONE, width=1.4)
        c.polygon([(x + s * a, b) for a, b in ((0.14, 2.3), (0.3, 2.75), (0.62, 2.72), (0.95, 2.1), (1.1, 1.15), (1.0, 0.85), (0.55, 1.05), (0.2, 1.2))], fill=tint(GONE, 0.75), color=GONE, width=1.1, layer=FILL)
    W = [(3.9, 6.0, "eye", ["splashes, vapour,", "dust"], (x - 0.62, 5.58), -1), (3.9, 2.6, "skin", ["liquids that do not fly:", "on hands and tools"], (x - 2.2, 2.0), -1),
         (9.6, 6.0, "breath", ["vapour, fine dust:", "most of what arrives"], (x + 0.2, 5.12), 1), (9.6, 2.6, "mouth", ["what sits on", "the fingers"], (x + 0.45, 4.62), 1)]
    for wx, wy, name, t, q, s in W:
        words(c, wx, wy + 0.65, name, pos="left" if s < 0 else "right", colour=MASS)
        words(c, wx, wy - 0.05, t, pos="left" if s < 0 else "right")
        c.segment((wx + (0.12 if s < 0 else -0.12), wy + 0.55), q, color=GREY, width=0.8, layer=MARK)
