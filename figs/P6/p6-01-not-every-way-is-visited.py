"""P6, Chapter 1, fig:thr-not-every-way. A field of ways with a few special specks, and the short path of a gas on it."""

from _p6_01 import BACK, ENERGY, FULL, GREY, MANY, MARK, WAY, math, page, random, rect, words

from chb.figlib import figure

SEED = 190                  # a path that ends far from its start; the walk itself is by chance


@figure("p6-01-not-every-way-is-visited", size=(FULL, 2.6), kind="map",
        alt="A wide shaded field stands for the ways that look alike from outside. Four small specks in it stand "
            "for special ways, such as all atoms in the left half. A crooked path begins at one speck and then "
            "stays in the field.")
def f(c):
    page(c, FULL, 2.6)
    x0, y0, x1, y1 = 0.3, 0.9, 13.0, 6.2
    rect(c, x0, y0, x1, y1, color=MANY, fill=MANY, k=0.86, layer=BACK)
    specks = ((2.4, 4.6), (10.9, 5.3), (7.2, 1.6), (11.6, 1.9))
    for p in specks:
        c.circle(p, 0.13, color=ENERGY, width=1.0, fill="white", layer=MARK)
    rnd = random.Random(SEED)
    p, path = [specks[0][0] + 0.13, specks[0][1]], []
    path.append(tuple(p))
    a = -0.4
    while len(path) < 170:
        a += rnd.gauss(0, 0.6)
        q = [p[0] + 0.2 * math.cos(a), p[1] + 0.2 * math.sin(a)]
        if x0 + 0.5 < q[0] < 9.4 and 2.1 < q[1] < 4.75 and all(math.dist(q, s) > 0.4 for s in specks[1:]):
            p = q
            path.append(tuple(p))
        else:
            a += 1.3
    c.path(path, color=WAY, width=1.1)
    c.point(path[-1], color=WAY, r=2.4)
    words(c, 2.4, 5.2, "all in the left half", color=ENERGY)
    words(c, 10.9, 5.75, "all in the right half", color=ENERGY)
    words(c, 6.9, 1.6, "all in one corner", pos="left", color=ENERGY)
    words(c, 11.6, 1.45, "all in one row", color=ENERGY)
    words(c, 6.65, 5.7, "ways that look alike from outside", color=MANY)
    words(c, *path[-1], "the path of the gas", pos="right", gap=5, color=WAY)
    words(c, 6.65, 0.4, "an idea, not to scale", color=GREY)
