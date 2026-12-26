"""P5, Chapter 10, fig:wid-check-safe. Three kinds of line and two numbers, with six empty boxes for a hook or a cross."""

import numpy as np
from _p5_10 import FULL, GREY, INK, MEET, TOOL, W, Graph, figure, lorentz, page, rect, say, says, seen

H, STEP = 2.95, 0.01
X = np.arange(-4, 4 + STEP / 2, STEP)
ROWS = ((["weak, and wide", "against the window"], 0.25, 1.6, 0.2), (["weak, and narrower", "than the window"], 0.25, 0.4, 1.6), (["black in the middle", "and narrower"], 30.0, 0.4, 1.6))


@figure("p5-10-check-which-number-is-safe", size=(FULL, H), kind="drawing",
        alt="Three rows. Each has a small picture of the true line and of what the machine shows, and two empty boxes, one for the height and one for the area. First a weak line that is wide against the window. Then a weak line that is narrower than the window. Then a line that is black in its middle and narrower than the window.")
def draw(c):
    page(c, FULL, H)
    for x, w in ((2.0, "the line"), (6.1, "true: thin line, seen: thick line"), (10.0, "height"), (12.0, "area")):
        say(c, x, 7.15, w, color=GREY)
    for k, (words, a, width, window) in enumerate(ROWS):
        y = 4.75 - 2.2 * k
        c.segment((0.2, y + 2.0), (W - 0.2, y + 2.0), color="#D1D5DB", width=0.7)
        say(c, 0.3, y + 1.1, words, pos="right")
        true = np.exp(-a * lorentz(X, 0, width))
        g = Graph(c, (4.3, y + 0.15, 7.9, y + 1.75), (-4, 4), (0, 1.05))
        g.line(list(zip(X[::4], true[::4], strict=True)), MEET, 0.9)
        g.line(list(zip(X[::4], seen(true, STEP, window)[::4], strict=True)), INK, 2.0)
        c.segment((g.r[0], g.r[1]), (g.r[2], g.r[1]), color=GREY, width=1.0)
        for x in (10.0, 12.0):
            rect(c, x - 0.45, y + 0.55, x + 0.45, y + 1.45, TOOL, "white", 1.2)
    says(c, W - 0.2, 0.15, "calculated")
