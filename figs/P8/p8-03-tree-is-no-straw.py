import math

from _p8_03 import EDGE, FILL, GREY, LEAF, MAIN, MARK, STRUT, WATER, WAX, area, box, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-tree-is-no-straw", size=(FULL, 3.0), kind="drawing",
        alt="Left, a tall tree with a blue line of water from the roots to a leaf. Middle, a piece of a pipe from the trunk: it is wide and "
            "full of water, and there is no surface in it. Right, the wall of a cell in the leaf from near: water between fine threads, with "
            "a small hollow surface in each gap, and air above.")
def tree(c):
    page(c, FULL, 3.0)
    # the tree
    x = 1.9
    c.segment((0.3, 0.75), (3.6, 0.75), color=GREY, width=1.0)
    c.path([(x - 0.24, 0.75), (x + 0.24, 0.75), (x + 0.07, 6.2), (x - 0.07, 6.2)], closed=True, color="#7A5410", width=0.9, fill=tint(WAX, 0.5), layer=FILL)
    for y, w in ((2.7, 1.25), (3.5, 1.1), (4.3, 0.95), (5.1, 0.75), (5.9, 0.5)):
        c.path([(x - w, y), (x + w, y), (x, y + 1.25)], closed=True, color=LEAF, width=0.9, fill=tint(LEAF, 0.72), layer=MAIN)
    c.path([(x, 0.3), (x, 5.3), (x + 0.45, 5.35)], color=EDGE, width=2.0, layer=MARK)
    c.circle((x, 1.6), 0.3, color="ink", width=0.8, layer=MARK)
    c.circle((x + 0.45, 5.35), 0.22, color="ink", width=0.8, layer=MARK)
    # a pipe
    x0, x1, y0, y1 = 4.7, 6.5, 1.0, 4.0
    c.segment((x + 0.3, 1.65), (x0 - 0.25, y1), color=GREY, width=0.6, dash="dotted")
    c.segment((x + 0.3, 1.5), (x0 - 0.25, y0), color=GREY, width=0.6, dash="dotted")
    box(c, x0, y0, x1, y1, WATER, 0.7)
    for q in (x0, x1):
        box(c, q - 0.22, y0, q + 0.22, y1, WAX, 0.45, FILL)
        c.segment((q - 0.22, y0), (q - 0.22, y1), color="#7A5410", width=0.9)
        c.segment((q + 0.22, y0), (q + 0.22, y1), color="#7A5410", width=0.9)
    c.arrow(((x0 + x1) / 2, 1.7), ((x0 + x1) / 2, 3.3), color=EDGE, width=1.6)
    c.text(((x0 + x1) / 2, 0.55), STRUT + "a pipe in the trunk:")
    c.text(((x0 + x1) / 2, 0.12), STRUT + "wide, full, no surface")
    # the wall of a cell
    a, b, y0, y1 = 8.0, 13.2, 1.0, 6.3
    c.segment((x + 0.62, 5.5), (a, y1), color=GREY, width=0.6, dash="dotted")
    c.segment((x + 0.62, 5.2), (a, 4.75), color=GREY, width=0.6, dash="dotted")
    r, step, line = 0.3, 0.87, 4.3
    centres = [(a + 0.42 + i * step, line) for i in range(6)]
    low = [(a, y0), (b, y0)]
    edge = [(b, line + 0.1)]
    gaps = []
    for (p, _), (q, _) in list(zip(centres, centres[1:], strict=False))[::-1]:
        u, v = q - r * math.cos(0.35), p + r * math.cos(0.35)
        h = line + r * math.sin(0.35)
        arc = [(u + (v - u) * k / 16, h - 0.16 * (1 - (2 * k / 16 - 1) ** 2)) for k in range(17)]
        gaps.append(arc)
        edge += arc
    edge.append((a, line + 0.1))
    area(c, [*low, *edge], WATER, 0.7)
    for arc in gaps:
        c.path(arc, color=EDGE, width=1.6, layer=MARK)
    for i, (p, q) in enumerate(centres):
        c.circle((p, q), r, color=LEAF, width=0.9, fill=tint(LEAF, 0.6), layer=MAIN)
        for k in range(1, 4):
            if i < 5 or k == 2:
                c.circle((p + step / 2 * (k % 2), q - 0.78 * k), r, color=LEAF, width=0.9, fill=tint(LEAF, 0.6), layer=MAIN)
    c.path([(a, y0), (b, y0), (b, y1), (a, y1)], closed=True, color=GREY, width=0.6)
    for x in (9.3, 10.6, 11.9):
        c.arrow((x, 4.85), (x, 5.55), color=GREY, width=1.0, dash="dashed")
    c.text((10.6, 5.95), STRUT + "air and vapour", color=GREY)
    c.text((10.6, 0.55), STRUT + "the wall of a cell in a leaf:")
    c.text((10.6, 0.12), STRUT + "gaps a thousand times narrower")
