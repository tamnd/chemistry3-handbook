"""S1, Chapter 11, fig:new-problem-find-the-way. Four old things on the left and four new things on the right. No line joins them."""

import numpy as np
from _s1 import CM, INK, Art, box, page, table, thing
from _s1_11 import SHIRT, arrow, bands, can, carton, news

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-11-problem-find-the-way", size=(FULL, 3.6), kind="drawing",
        alt="On the left, with numbers: 1 an old newspaper, 2 a glass jar, 3 a can, 4 an old shirt with green stripes. On the right, with letters: A a new jar with a lid, "
            "B a cloth with green stripes on a table, C a new box of card, D a new can. In the middle are four dots on each side.")
def find_the_way(c):
    page(c, FULL, 3.6)
    a, h = Art(c), (CM * 3.6 - 0.1 - 0.6) / 4
    for k in range(4):
        y = 0.05 + (3 - k) * (h + 0.2)
        for x0, x1, name in ((0.05, 4.4, str(k + 1)), (9.05, 13.4, "ABCD"[k])):
            a.shape(box(x0, y, x1, y + h, 0.25), "#FFFFFF", "#C9B99C", 1.2)
            c.text((x0 + 0.5, y + h - 0.5), rf"\textbf{{{name}}}", size="LARGE", color=INK)
        a.dot((4.95, y + h / 2), 0.14, INK)
        a.dot((8.5, y + h / 2), 0.14, INK)
        p, q = Art(c, (2.5, y + 0.12), 0.8), Art(c, (11.5, y + 0.12), 0.8)
        if k == 0:
            news(p.sub(s=0.98))
            thing(q.sub((0, 0.05), 0.95), "jar", "glass")
            q.shape(box(-0.5, 1.78, 0.5, 2.12, 0.06), "#E4483C", "#8E241C", 1.2)
        elif k == 1:
            thing(p.sub((0, 0.05), 0.98), "jar", "glass")
            table(c, 9.95, 13.05, y + 1.5, 0.55, leg=y + 0.12)
            s = np.array([(-1.15, 0.0), (1.15, 0.0), (0.95, 0.55), (-0.95, 0.55)])
            r = Art(c, (11.5, y + 0.95))
            bands(r, s, 0.18, 0.09)
            r.shape([(-1.15, 0.0), (1.15, 0.0), (1.12, -0.45), (-1.12, -0.45)], "#FFFFFF", INK, 1.2)
            for u in np.arange(-0.95, 1.0, 0.32):
                r.stroke([(u, -0.04), (u, -0.41)], "#3E9B5B", 2.8, soft=False)
        elif k == 2:
            can(p.sub(s=0.88), "aluminium", sign=False)
            carton(q.sub(s=1.0))
        else:
            bands(p.sub(s=1.0), np.array(SHIRT), 0.3, 0.15)
            can(q.sub(s=0.88), "aluminium", sign=False)
    arrow(a, [(5.75, 4.55), (7.75, 4.55)], 5.0, 0.36)
