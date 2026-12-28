"""M3, Chapter 8: blocks with one direction, their walls, and what a field does to them."""

import math

from _m3 import CERAMIC, GREY, LINE, METAL, page, panel, rect, says, words
from _m3_08 import DOWN, UP, moment, round_field, slabs
from _micro import cells, middle, shrink, starts

from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

WALL = "#B91C1C"


@figure("m3-08-one-block-or-four", size=(FULL, 2.9), kind="drawing",
        alt="The same crystal three times, with the lines of its field. With one block the lines leave at the top and go far round the piece to the bottom. With two blocks they go over the top "
            "from one block into the other. With four blocks only short bows are left at the ends.")
def blocks(c):
    page(c, FULL, 2.9)
    for x, n in ((2.3, 1), (6.7, 2), (11.1, 4)):
        w, y0, y1 = 1.7, 2.6, 5.2
        widths = [w / n] * n
        round_field(c, x - w / 2, y0, y1, widths, (x - 2.05, 1.0, x + 2.05, 6.9), {1: 0.24, 2: 0.17, 4: 0.105}[n])
        slabs(c, x - w / 2, y0, y1, widths, length=1.5)
        words(c, x, 0.7, ("one block", "two blocks", "four blocks")[(1, 2, 4).index(n)])
    for v in (4.5, 8.9):
        c.segment((v, 0.9), (v, 6.9), color="light", width=0.8, layer=BACK)
    says(c, 13.35, 0.2, "computed lines of a flat piece")


@figure("m3-08-wall-between-blocks", size=(FULL, 1.75), kind="particles",
        alt="A row of thirteen atoms, each with an arrow. The first arrow points up, each next one is turned by 15 degrees to the right, and the last one points down.")
def wall(c):
    page(c, FULL, 1.75)
    rect(c, 0.3, 1.15, 1.75, 3.9, colour=None, width=0, fill=tint(UP, 0.82), layer=BACK)
    rect(c, 11.65, 1.15, 13.1, 3.9, colour=None, width=0, fill=tint(DOWN, 0.82), layer=BACK)
    for i in range(13):
        x, a = 1.0 + 0.95 * i, 90 - 15 * i
        c.circle((x, 2.5), 0.42, fill="#FFFFFF", color=GREY, width=0.8, layer=FILL)
        moment(c, x, 2.5, a, 0.84, UP if a > 1 else DOWN if a < -1 else WALL, 2.3)
    c.path([(1.95, 1.45), (11.45, 1.45)], arrow="<->", color=WALL, width=1.4)
    words(c, 6.7, 1.05, "the wall", colour=WALL)
    words(c, 1.0, 0.75, "block, up")
    words(c, 12.4, 0.75, "block, down")
    words(c, 6.7, 3.65, "the dear direction, in the middle", colour="mutedtext")
    c.segment((6.7, 3.4), (6.7, 3.0), color=GREY, width=0.8)
    says(c, 13.35, 0.25, "drawn")


@figure("m3-08-field-moves-walls", size=(FULL, 2.3), kind="drawing",
        alt="Three pieces of iron with four blocks each. Without a field the blocks that point up and down are equally wide. In a weak field up the blocks that point up are wider, and in a "
            "stronger field they fill nearly the whole piece.")
def field(c):
    page(c, FULL, 2.3)
    for x, s, f, w in ((1.0, 0.5, 0, "no field"), (5.4, 0.72, 0.8, "a weak field"), (9.8, 0.93, 1.6, "a stronger field")):
        W = 2.9
        slabs(c, x, 1.7, 4.7, [W / 2 * s, W / 2 * (1 - s)] * 2, length=1.5, arrows=s == 0.5)
        if s != 0.5:
            for k in (0, 1):
                moment(c, x + W / 2 * (k + s / 2), 3.2, 90, 1.5 + (0.4 if s > 0.9 else 0))
                if s < 0.9:
                    moment(c, x + W / 2 * (k + (1 + s) / 2), 3.2, -90, 1.5, DOWN, 1.7)
        if f:
            c.path([(x - 0.4, 3.2 - f / 2), (x - 0.4, 3.2 + f / 2)], arrow="->", color="#0F766E", width=3.4)
            words(c, x - 0.62, 3.2, "$H$", colour="#0F766E", pos="left")
        words(c, x + W / 2, 1.3, w)
        words(c, x + W / 2, 5.05, f"{100 * s:.0f}" + r"\,\% up", colour="mutedtext")
    says(c, 13.35, 0.5, "drawn")


def nail(c, x, y0, y1, w=0.95):
    """The outline of a nail with its head at the top."""
    m = x + w / 2
    c.path([(x - 0.45, y1), (x + w + 0.45, y1), (x + w + 0.45, y1 + 0.3), (x - 0.45, y1 + 0.3)], closed=True, color=LINE, width=1.4, fill=tint(METAL, 0.6))
    c.path([(x, y0), (m, y0 - 0.75), (x + w, y0)], closed=True, color=LINE, width=1.4, fill=tint(METAL, 0.6))


@figure("m3-08-nail-before-and-after", size=(FULL, 2.8), kind="drawing",
        alt="A nail three times. New: the blocks up and down are equally wide. On a magnet: nearly the whole nail points up. After the magnet: the blocks have come back, the walls rest on small "
            "dots, and the blocks that point up are a little wider.")
def nails(c):
    page(c, FULL, 2.8)
    y0, y1 = 2.1, 5.2
    for x, name, s in ((1.55, "new", [0.5, 0.5]), (5.9, "on the magnet", [0.93, 0.07]), (10.3, "afterwards", [0.62, 0.38])):
        W = 1.5
        nail(c, x, y0, y1, W)
        ws = [W / 2 * v for v in s] * 2
        slabs(c, x, y0, y1, ws, length=1.3)
        words(c, x + W / 2, 0.75, name)
        if name == "afterwards":
            for u, v in ((x + ws[0], 2.8), (x + ws[0] + ws[1], 4.5), (x + 2 * ws[0] + ws[1], 3.5)):
                c.circle((u, v), 0.1, fill=LINE, color=LINE, width=0.6, layer=MARK)
            c.segment((x + 2 * ws[0] + ws[1] + 0.12, 3.5), (12.25, 3.9), color=GREY, width=0.8, layer=MARK)
            words(c, 12.3, 4.0, ["a foreign", "grain"], pos="right")
    rect(c, 5.75, 5.95, 7.55, 6.8, colour="#7C3AED", width=1.4, fill=tint("#7C3AED", 0.75))
    words(c, 6.65, 6.37, "magnet")
    says(c, 13.35, 0.3, "drawn, the blocks far too wide")


@figure("m3-08-check-why-nothing", size=(FULL, 2.0), kind="drawing",
        alt="Two pieces of iron, a and b, both 6 centimetres wide. In piece a the blocks up are 1.0, 1.5 and 0.5 centimetres wide and the blocks down 1.4, 0.6 and 1.0. In piece b the "
            "blocks up are 2.0, 1.0 and 1.5 centimetres wide and the blocks down 0.4, 0.5 and 0.6.")
def nothing(c):
    page(c, FULL, 2.0)
    a, b = [1.0, 1.4, 1.5, 0.6, 0.5, 1.0], [2.0, 0.4, 1.0, 0.5, 1.5, 0.6]
    assert abs(sum(a[::2]) - 3) < 1e-9 and abs(sum(a[1::2]) - 3) < 1e-9 and abs(sum(b[::2]) - 4.5) < 1e-9 and abs(sum(b[1::2]) - 1.5) < 1e-9
    for x, w, name in ((0.4, a, "a"), (7.0, b, "b")):
        slabs(c, x, 1.3, 4.1, w, length=1.4)
        words(c, x + 3.0, 4.5, rf"\textbf{{{name}}}")
        for i in range(7):
            c.segment((x + i, 1.05), (x + i, 1.2), width=0.9)
        c.segment((x, 1.05), (x + 6, 1.05), width=0.9)
        for i in (0, 2, 4, 6):
            words(c, x + i, 0.75, str(i))
    says(c, 13.35, 0.25, "drawn, the scale has equal steps")


@figure("m3-08-walls-that-get-stuck", size=(FULL, 2.6), kind="drawing",
        alt="Left one large crystal. A wall runs from left to right through it, and the part behind it points down already. Right a piece of small grains with borders between them. Two grains have "
            "turned, and all others still point up.")
def stuck(c):
    page(c, FULL, 2.6)
    x0, y0, W, H = 0.4, 1.3, 5.9, 4.3
    rect(c, x0, y0, x0 + 2.6, y0 + H, colour=None, width=0, fill=tint(DOWN, 0.78), layer=FILL)
    rect(c, x0 + 2.6, y0, x0 + W, y0 + H, colour=None, width=0, fill=tint(UP, 0.78), layer=FILL)
    c.segment((x0 + 2.6, y0), (x0 + 2.6, y0 + H), color=WALL, width=2.6)
    rect(c, x0, y0, x0 + W, y0 + H, colour=LINE, width=1.4)
    for i in range(3):
        for j in range(3):
            u, v = x0 + (0.55, 1.35, 2.1)[i], y0 + 0.8 + 1.35 * j
            moment(c, u, v, -90, 0.8, DOWN)
            moment(c, x0 + (3.7, 4.55, 5.35)[i], v, 90, 0.8, UP)
    for v in (y0 + 1.45, y0 + 2.85):
        c.path([(x0 + 2.65, v), (x0 + 3.35, v)], arrow="->", color=WALL, width=2.4)
    x1 = 7.1
    seeds = starts(22, W, H, 4)
    polys = cells(seeds, W, H)
    rect(c, x1, y0, x1 + W, y0 + H, colour=LINE, width=1.4, fill="#D5DAE1", layer=BACK)
    turned = sorted(range(len(seeds)), key=lambda i: (seeds[i][0] - 0.6) ** 2 + (seeds[i][1] - 2.2) ** 2)[:2]
    for i, p in enumerate(polys):
        s = -1 if i in turned else 1
        colour = UP if s > 0 else DOWN
        q = [(x1 + u, y0 + v) for u, v in shrink(p, 0.055)]
        c.path(q, closed=True, color=WALL if s < 0 else colour, width=2.2 if s < 0 else 0.7, fill=tint(colour, 0.78), layer=FILL)
        u, v = middle(p)
        ys = [b0 + (b1 - b0) * (u - a0) / (a1 - a0) for (a0, b0), (a1, b1) in zip(p, p[1:] + p[:1]) if (a0 - u) * (a1 - u) < 0]
        moment(c, x1 + u, y0 + v, 90 * s, min(0.62, 1.6 * min(max(ys) - v, v - min(ys))), colour)
    words(c, x0 + W / 2, 0.85, "one crystal: the wall runs on")
    words(c, x1 + W / 2, 0.85, "small grains: it stops at each border")
    says(c, 13.35, 0.3, "drawn")
    c.path([(x0 + W + 0.4, y0 + 0.9), (x0 + W + 0.4, y0 + 0.1)], arrow="->", color="#0F766E", width=3.0)
    words(c, x0 + W + 0.4, y0 + 1.2, "$H$", colour="#0F766E")
