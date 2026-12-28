"""T4, Chapter 13: a works of one owner as a tree"""

from _t4_13 import figure, FULL, GONE, MARK, MASS, page, rect, RIGHT, ROUND, says, tint, WATER, words

H = 3.0


@figure("t4-13-one-river-many-plants", size=(FULL, H), kind="drawing",
        alt="A river at the left and a tree of dots that grows to the right: three raw materials, six base chemicals, thirteen things made from them, and twenty-seven products. Below stand numbers of the owner: 10 square kilometres of ground, 125 plants, 2,850 kilometres of pipes, 15 million tonnes of steam a year.")
def f(c):
    page(c, FULL, H)
    rect(c, 0.1, 1.95, 0.85, 7.0, colour=None, width=0, fill=tint(WATER, 0.6))
    for y in (2.6, 3.7, 4.8, 5.9):
        c.path([(0.2, y), (0.35, y + 0.1), (0.5, y), (0.65, y + 0.1), (0.78, y)], color=WATER, width=1.0)
    columns = ((2.0, 3, 0.26, GONE), (5.0, 6, 0.2, MASS), (8.2, 13, 0.14, RIGHT), (12.0, 27, 0.075, ROUND))

    def spots(n):
        return [2.2 + 4.4 * (k + 0.5) / n for k in range(n)]

    for (xa, na, ra, _), (xb, nb, rb, ink) in zip(columns, columns[1:]):
        for k, y in enumerate(spots(nb)):
            j = min(int(na * (k + 0.5) / nb), na - 1)
            c.segment((xa + ra, spots(na)[j]), (xb - rb, y), color=ink, width=0.9)
            if k % 5 == 2 and j + 1 < na:
                c.segment((xa + ra, spots(na)[j + 1]), (xb - rb, y), color=ink, width=0.6, dash="dashed")
    for x, n, r, ink in columns:
        for y in spots(n):
            c.circle((x, y), r, color=ink, width=1.0, fill=tint(ink, 0.55), layer=MARK)
    for x, text in ((2.0, ["a few raw", "materials"]), (5.0, ["base", "chemicals"]), (8.2, ["what is made", "from them"]), (12.0, ["thousands of", "products"])):
        words(c, x, 7.25, text)
    words(c, 0.48, 7.25, "river")
    for x, big, small in ((1.75, "10 km$^2$", "of ground"), (4.95, "125 plants", "on it"), (8.2, "2,850 km", "of pipes"), (11.6, "15 million t", "of steam a year")):
        words(c, x, 1.4, big, colour=MASS)
        words(c, x, 0.98, small)
    says(c, 13.3, 0.25, "claimed by the owner; the tree is drawn as an idea")
