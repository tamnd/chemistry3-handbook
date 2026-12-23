"""S15, Chapter 10, fig:lit-lab-eggshell. The two cups of the lab, the pour cup and the scale."""

import random

from _s15 import MARK, open_cup, page, pocket_scale
from _s15_10 import words

from chb.figlib import FULL, figure


@figure("s15-10-lab-eggshell", size=(FULL, 2.35), kind="drawing",
        alt="Three cups and a pocket scale. The shell cup has vinegar with crumbs and bubbles and a loose paper cover. The blank cup has only vinegar and a loose paper cover. The pour cup is empty. The scale shows 0.00 g and stands ready.")
def draw(c):
    page(c, FULL, 2.35)
    for x, name, k in ((1.9, "shell", 0), (5.3, "blank", 1), (8.3, "pour", 2)):
        open_cup(c, x, 1.5, w=2.4 if k < 2 else 1.9, h=1.9 if k < 2 else 1.5, level=0.0 if k == 2 else 0.5)
        words(c, x, 1.05, f"{name} cup")
        if k < 2:
            c.path([(x - 1.45, 3.44), (x - 0.5, 3.5), (x + 0.6, 3.46), (x + 1.45, 3.54)], width=2.0, color="#9CA3AF")
    rng = random.Random(4)
    for i in range(16):
        u, v = 1.9 + rng.uniform(-0.7, 0.7), 1.57 + rng.uniform(0, 0.12)
        c.path([(u - 0.07, v), (u + 0.05, v - 0.03), (u + 0.08, v + 0.06), (u - 0.03, v + 0.08)], closed=True, width=0.5, fill="#E7D3B8")
    for i in range(12):
        c.circle((1.9 + rng.uniform(-0.7, 0.7), 1.8 + rng.uniform(0, 0.55)), rng.uniform(0.03, 0.06), width=0.5, fill="white")
    words(c, 3.6, 4.6, "loose covers of paper", color=MARK)
    c.path([(2.9, 4.35), (2.2, 3.65)], width=0.7, color=MARK)
    c.path([(4.3, 4.35), (5.0, 3.65)], width=0.7, color=MARK)
    words(c, 1.9, 0.5, "shell and vinegar")
    words(c, 5.3, 0.5, "only vinegar")
    words(c, 8.3, 0.5, "empty again")
    pocket_scale(c, 11.6, 1.5, "0.00 g")
