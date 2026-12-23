"""S1, Chapter 10, fig:frm-problem-labels. Problem: three labels of clothes."""

from _s1 import Art, box, ground, page, thing
from _s1_10 import jumper

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-problem-labels", size=(FULL, 2.4), kind="drawing",
        alt="Three pieces of clothing with a large label on each. A red jumper: wool. A shirt: cotton. A blue pair of trousers: polyester.")
def problem_labels(c):
    page(c, FULL, 2.4)
    w = 4.3
    for k, word in enumerate(("wool", "cotton", "polyester")):
        x = 0.05 + k * (w + 0.23)
        ground(c, x, 0.05, x + w, 2.4 * 2.54 - 0.05)
        q = Art(c, (x + w / 2, 2.1), 1.55)
        if k == 0:
            jumper(q)
        elif k == 1:
            thing(q, "shirt", "cloth")
        else:
            q.shape([(-0.62, 2.35), (0.62, 2.35), (0.82, 0.1), (0.2, 0.1), (0.0, 1.55), (-0.2, 0.1), (-0.82, 0.1)], "#5B8FCB", "#2F4F7A", 1.4)
            q.stroke([(-0.63, 2.12), (0.63, 2.12)], "#2F4F7A", 1.2, soft=False)
        a = Art(c, (x + w / 2, 1.05))
        a.shape(box(-1.65, -0.58, 1.65, 0.58, 0.08), "#FFFFFF", "#2B2B33", 1.3)
        a.word((0, 0), word)
