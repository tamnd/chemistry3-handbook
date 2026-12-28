"""M3, Chapter 2, Section 2.5. How many phases and how many grains?"""

# names
from _m3 import LINE, page, says, soft
from _micro import cells, grains, rows

from chb.figlib import FULL, LABEL, figure
# end

H = 2.1


@figure("m3-02-check-mark-the-phases", size=(FULL, H), kind="drawing",
        alt="A solid with seven patches and two white holes. Five patches are grey and two are orange. In each patch short lines run in another direction.")
def draw(c):
    page(c, FULL, H)
    polys = cells([(1.7, 3.2), (2.4, 0.9), (4.9, 2.5), (7.0, 0.7), (7.9, 3.2), (10.3, 1.2), (11.6, 3.3)], 12.8, 4.2)
    grains(c, polys, 0.33, 0.8, fill=lambda i: "#F5B971" if i in (2, 5) else "#D7DBE0", width=1.3)
    for p, angle in zip(polys, (15, 100, 50, 165, 75, 125, 30), strict=True):
        rows(c, p, 0.33, 0.8, angle, 0.33, color="#374151", width=0.8, inset=0.22)
    def corner(i, j, k):
        near = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) < 1e-6
        return next(p for p in polys[i] if any(near(p, q) for q in polys[j]) and any(near(p, q) for q in polys[k]))
    for (i, j, k), r in (((0, 1, 2), 0.36), ((4, 5, 6), 0.42)):
        x, y = corner(i, j, k)
        c.path([(0.33 + x + r * a, 0.8 + y + r * b) for a, b in soft([(-1, -0.4), (0, -1), (1, -0.5), (0.8, 0.7), (-0.2, 1), (-0.9, 0.5)], closed=True)],
               closed=True, fill="#FFFFFF", color=LINE, width=1.3, layer=LABEL)
    says(c, 13.35, 0.3, "drawn, for the question")
