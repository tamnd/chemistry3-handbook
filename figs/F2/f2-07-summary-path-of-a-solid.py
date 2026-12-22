"""F2, Chapter 7, fig:cry-summary-path. The way of a solid through the chapter, and where it leaves the way."""

from _f2_07 import DEEP, PUSH, STEEL, WATER, dots, flask, funnel, heap, plate_funnel
from _f2_07_clean import DIRT, PRODUCT, conical, lid, plate_crystal

from chb.figlib import FULL, figure

from _f2_04 import scale  # isort: skip


def few(c, y):
    for p, s, t in (((-1.6, 0.36), 1.05, 3), ((1.45, 0.34), 1.1, -2), ((0.0, 0.9), 1.0, 12), ((-1.9, 1.05), 0.7, 40), ((1.9, 1.05), 0.65, -38)):
        plate_crystal(c, (p[0], p[1] + y), s, t)


def layer(c, y):
    for k in range(9):
        plate_crystal(c, (-2.2 + 0.55 * k, y + 1.82 + 0.22 * (k % 2)), 0.45, 25 * (-1) ** k)


@figure("f2-07-summary-path-of-a-solid", size=(FULL, 3.5), panels=6, cols=3, kind="map",
        alt="Six small pictures with a word over each. Dissolve: a flask with a clear liquid and a few dark dots. Filter hot: a cone funnel holds dark grains. Cool: crystals on the ground of a flask. "
            "Filter: crystals on a suction funnel. Wash: drops fall on the crystals. Dry and weigh: a heap on a scale. Red arrows to the side of four of them say what leaves the way: a film on the paper, "
            "what the cold liquor holds, a little with each wash, and at last only water.")
def path(*panels):
    names = ["dissolve", "filter hot", "cool", "filter", "wash", "dry, weigh"]
    lost = [(), ("a film on", "the paper"), (), ("what the cold", "liquor holds"), ("a little", "each time"), ("only", "water")]
    for i, c in enumerate(panels):
        c.view(-4.8, 15.4, -0.8, 16.6)
        c.text((0, 15.9), f"{i + 1}. {names[i]}", gap=0)
        c.segment((-4.2, -0.1), (4.2, -0.1), color=STEEL, width=1.6)
        for k, line in enumerate(lost[i]):
            c.text((7.4, 7.9 - 2.1 * k), line, pos="right", gap=0, size="small", color=PUSH)
        if lost[i]:
            c.arrow((4.3, 6.85), (7.0, 6.85), color=PUSH, width=1.5)
    a, b, d, e, f, g = panels
    conical(a, (0, 0), level=4.0, fill=DEEP)
    dots(a, lambda u, v: True, (-2.4, 2.4, 0.2, 0.6), 7, 0.13, 5, DIRT, 0.5)
    beneath(b)
    conical(d, (0, 0), level=4.0)
    few(d, 0)
    lid(d, (0, 10.5))
    for c in (e, f):
        plate_funnel(c, (0, 8.8), stem=4.0, h=3.0, cake=0.0, w=5.0)
        layer(c, 8.8)
        flask(c, (0, 0), w=6.4, h=8.8, level=2.0, fill=DEEP, arm=False)
    for x, y in ((-1.2, 13.4), (0.1, 13.0), (1.3, 13.5)):
        f.circle((x, y), 0.16, fill=WATER, color=None)
    top = scale(g, 0, 0, "1.72 g", w=9.6, h=3.0)
    heap(g, 0, top, 4.6, 1.8, colour=PRODUCT)


def beneath(c):
    conical(c, (0, 0), w=5.6, h=6.6, level=1.4, fill=DEEP)
    funnel(c, (0, 7.4), side=4.4, stem=2.0, paper=3.7)
    dots(c, lambda u, v: abs(u) < (v - 8.05) * 0.45, (-1.0, 1.0, 8.1, 9.8), 9, 0.13, 5, DIRT, 0.4)
