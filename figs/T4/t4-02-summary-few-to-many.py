"""T4, Chapter 2, fig:fed-summary-few-to-many. From ten raw materials through seven carriers to very many substances."""

from _t4_02 import BACK, ENERGY, FULL, GREY, MARK, MASS, RIGHT, figure, page, words


@figure("t4-02-summary-few-to-many", size=(FULL, 2.9), kind="drawing",
        alt="Four columns of points that get more numerous from left to right: ten raw materials, seven carriers, the branches, and tens of thousands of substances. Thin lines join each column to the next.")
def views(c):
    page(c, FULL, 2.9)
    cols = ((1.6, 10, "#7C4A2D"), (4.7, 7, RIGHT), (8.2, 24, MASS), (11.9, 72, ENERGY))
    where = []
    for x, n, colour in cols:
        high = {10: 4.6, 7: 2.9, 24: 4.7, 72: 5.0}[n]
        where.append([(x, 4.0 - high / 2 + high * i / (n - 1)) for i in range(n)])
    for a, b in zip(where, where[1:], strict=False):
        few, many = (a, b) if len(a) < len(b) else (b, a)
        for i, q in enumerate(many):
            c.segment(few[i * len(few) // len(many)], q, color=GREY, width=0.45, layer=BACK)
    for (_, n, colour), pts in zip(cols, where, strict=True):
        for p in pts:
            c.circle(p, {10: 0.17, 7: 0.24, 24: 0.08, 72: 0.03}[n], color=colour, width=0.6, fill=colour, layer=MARK)
    for (x, _, colour), low in zip(cols, (["ten raw", "materials"], ["seven", "carriers"], ["the large", "branches"], ["tens of thousands", "of substances"]), strict=True):
        words(c, x, 0.7, low, colour=colour)
