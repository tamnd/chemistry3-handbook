"""E1, Chapter 6, fig:pan-fat. An egg on a dry pan, and an egg with oil and steam below it."""

from _e1 import FAT, page
from _e1_06 import CHROME, HOLD, STEEL, WHITE, chain, quad, tint, wavy

from chb.figlib import BACK, FILL, FULL, MARK, figure


def pan_floor(c, x0, x1, y):
    """A floor with two scratches and its skin. Gives the line of its upper side."""
    top = [(x0, y), (x0 + 1.5, y), (x0 + 1.75, y - 0.3), (x0 + 2.0, y), (x0 + 3.9, y), (x0 + 4.2, y - 0.38), (x0 + 4.5, y), (x1, y)]
    c.path([(x0, y - 0.95), *top, (x1, y - 0.95)], closed=True, color=None, fill=tint(STEEL, 0.55), layer=FILL)
    c.path(top, color=CHROME, width=2.6, layer=MARK)
    return top


@figure("e1-06-fat-in-between", size=(FULL, 2.1), kind="drawing",
        alt="Two cuts through the contact of an egg and a pan. Left the white of the egg fills the scratches of a dry pan, and the chains in it are "
            "tied to the purple skin by many short lines. Right a layer of pale brown oil with round bubbles of steam lies between the egg and the "
            "pan, and no chain touches the skin.")
def between(c):
    page(c, FULL, 2.1)
    y, up = 1.85, 4.5
    x0, x1 = 0.1, 6.2
    top = pan_floor(c, x0, x1, y)
    c.path([*top, (x1, up), (x0, up)], closed=True, color=None, fill=WHITE, layer=BACK)
    for k in range(3):
        pts = wavy(x0 + 0.1, x1 - 0.1, y + 0.33 + 0.6 * k, 0.15, 1.5 + 0.2 * k, 1.4 * k)
        chain(c, pts, [], width=1.3)
        if k == 0:
            for p in pts[4::7]:
                if abs(p[0] - x0 - 1.75) > 0.25 and abs(p[0] - x0 - 4.2) > 0.3:
                    c.segment(p, (p[0], y + 0.03), color=HOLD, width=1.2, dash="densely dashed", layer=MARK)
    x0, x1 = 7.2, 13.3
    top = pan_floor(c, x0, x1, y)
    line = wavy(x0, x1, y + 0.72, 0.07, 1.9, 0.6)
    c.path([*top, *line[::-1]], closed=True, color=FAT, width=0.6, fill=tint(FAT, 0.68), layer=BACK)
    c.path([*line, (x1, up), (x0, up)], closed=True, color=None, fill=WHITE, layer=BACK)
    for k in range(3):
        chain(c, wavy(x0 + 0.1, x1 - 0.1, y + 1.02 + 0.45 * k, 0.12, 1.5 + 0.2 * k, 1.4 * k), [], width=1.3)
    for u, v, r in ((0.7, 0.45, 0.2), (2.6, 0.5, 0.24), (3.3, 0.36, 0.14), (5.2, 0.46, 0.22), (1.9, 0.3, 0.12), (4.75, 0.3, 0.1)):
        c.circle((x0 + u, y + v), r, fill="white", color=FAT, width=0.7, layer=FILL)
    for x, words in ((3.15, "a dry pan"), (10.25, "a pan with oil")):
        c.text((x, 5.0), words, pos="center")
        c.text((x, 1.15), "pan", pos="center")
        c.text((x, 4.27), "egg", pos="center")
    c.text((3.15, 0.45), "the chains reach the skin", pos="center")
    c.text((10.25, 0.45), "oil and steam keep them away", pos="center")
