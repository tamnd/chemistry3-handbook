"""S1, Chapter 11, fig:new-problem-mixed-steps. Four steps of the new paper in the wrong order. The right order is C, A, D, B."""

import numpy as np
from _s1 import CM, INK, WATER, WATER_EDGE, Art, bowl, box, drop, oval, page, thing, tube
from _s1_11 import mash, news, scraps

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-11-problem-mixed-steps", size=(FULL, 3.3), kind="drawing",
        alt="Four pictures with letters. A: pieces of paper and a wooden spoon in a bowl of water. B: a grey sheet lies flat on a pink towel. C: a page of a newspaper torn "
            "in two, with small pieces under it. D: a sieve with grey mash over a bowl, and drops fall from it.")
def mixed_steps(c):
    page(c, FULL, 3.3)
    a, w, h = Art(c), 6.55, (CM * 3.3 - 0.35) / 2
    at = []
    for k, name in enumerate("ABCD"):
        x, y = 0.05 + k % 2 * (w + 0.25), 0.05 + (1 - k // 2) * (h + 0.25)
        a.shape(box(x, y, x + w, y + h, 0.25), "#FFFFFF", "#C9B99C", 1.2)
        c.text((x + 0.5, y + h - 0.5), rf"\textbf{{{name}}}", size="LARGE", color=INK)
        at.append((x + w / 2, y))
    x, y = at[0]
    q = Art(c, (x, y + 0.45), 1.65)
    bowl(q, 0.6)
    q.made(tube([(0.3, 0.5), (0.72, 1.12), (1.2, 1.85)], 0.15, 0.2), "wood", 60)
    scraps(q.sub((0, 0.55)), ((-0.8, 0.0, 10), (-0.4, 0.08, -30), (0.0, 0.0, 40), (0.4, 0.07, 5), (0.8, 0.0, -20), (-0.2, -0.22, 60), (0.45, -0.2, 15), (-0.62, -0.2, 0)), 0.17)
    x, y = at[1]
    q = Art(c, (x + 0.15, y + 1.35), 1.35)
    q.shape([(-1.9, -0.5), (1.9, -0.5), (1.55, 0.62), (-1.55, 0.62)], "#F4A9A0", "#A5463C", 1.3)
    for u in (-0.94, 0.94):
        q.stroke([(1.82 * u, -0.5), (1.5 * u, 0.62)], "#FFFFFF", 2.4, soft=False)
    mash(q, np.array([(-1.2, -0.26), (-0.3, -0.3), (0.5, -0.25), (1.2, -0.28), (0.98, 0.4), (0.2, 0.43), (-0.6, 0.39), (-1.0, 0.42)]), step=0.12)
    x, y = at[2]
    q = Art(c, (x, y + 1.35))
    news(q.sub((-0.95, 0), 1.0, turn=9), 1.35, 2.2)
    news(q.sub((0.95, 0), 1.0, turn=-9), 1.35, 2.2, cat=False)
    scraps(Art(c, (x, y + 0.42), 1.25))
    x, y = at[3]
    q = Art(c, (x - 0.1, y + 0.35), 1.2)
    bowl(q, 0.5)
    for u, v in ((-0.5, 1.3), (-0.05, 1.12), (0.4, 1.32), (0.72, 1.15)):
        drop(q, (u, v), 0.1, WATER, WATER_EDGE)
    q = q.sub((0, 1.98))
    q.shape(tube([(1.15, 0.0), (2.3, 0.18)], 0.2), "#CFE0F5", "#3D66A8", 1.2)
    q.shape([(-1.2, 0.12), (1.2, 0.12), (1.08, -0.3), (-1.08, -0.3)], "#CFE0F5", "#3D66A8", 1.3)
    for u in np.arange(-0.96, 1.0, 0.16):
        q.stroke([(u, -0.28), (1.05 * u, 0.1)], "#3D66A8", 0.8, soft=False)
    mash(q, oval((0, 0.12), 1.12, 0.2), step=0.12)
