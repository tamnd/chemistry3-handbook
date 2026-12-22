"""P2, Chapter 4, fig:why-film-backward. Four films of two pictures each. Two of them run backward."""

import math

from _p2_04 import DYE, WATER, cube

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

W, H, STEP = 2.9, 2.6, 3.4


def glass(c, x, y, spread):
    """A glass of water with a drop of dye: together, or spread through all the water."""
    x0, x1, top = x + 0.6, x + 2.3, y + 1.85
    c.path([(x0, y + 0.3), (x1, y + 0.3), (x1, top), (x0, top)], closed=True, color=None, layer=BACK,
           fill=tint(DYE, 0.62) if spread else tint(WATER, 0.86))
    c.segment((x0, top), (x1, top), color="muted", width=0.6)
    c.path([(x0, y + 2.2), (x0, y + 0.3), (x1, y + 0.3), (x1, y + 2.2)], width=1.0)
    if not spread:
        c.circle(((x0 + x1) / 2, y + 1.45), 0.2, color=DYE, fill=DYE)


def swing(c, x, y, side):
    """A ball on a thread, at one end of its swing."""
    top, a = (x + W / 2, y + 2.4), math.radians(28 * side)
    p = (top[0] + 1.75 * math.sin(a), top[1] - 1.75 * math.cos(a))
    c.segment((top[0] - 0.6, top[1]), (top[0] + 0.6, top[1]), width=1.2)
    c.segment(top, p, width=0.7)
    c.arc(top, 1.75, 270 - 28, 270 + 28, color="muted", width=0.5, dash="dashed")
    c.circle(p, 0.24, fill="muted", color="ink")


SHARDS = ([(0, 0), (0.75, 0.05), (0.5, 0.62), (0.12, 0.7)], [(0, 0), (0.62, 0), (0.62, 0.5), (0.2, 0.28)],
          [(0, 0.1), (0.5, 0), (0.62, 0.42), (0.25, 0.6)], [(0, 0), (0.4, 0.05), (0.3, 0.4)])


def cup(c, x, y, whole):
    """A cup on a table, or its pieces."""
    c.segment((x + 0.15, y + 0.3), (x + W - 0.15, y + 0.3), width=0.8)
    grey = tint("muted", 0.7)
    if whole:
        c.path([(x + 1.9 + 0.32 * math.sin(math.pi * k / 20), y + 1.12 + 0.35 * math.cos(math.pi * k / 20))
                for k in range(21)], width=2.2, color="muted")
        c.path([(x + 0.95, y + 0.3), (x + 1.75, y + 0.3), (x + 1.95, y + 1.65), (x + 0.75, y + 1.65)], closed=True,
               fill=grey, width=0.9)
        return
    for (dx, dy), pts in zip(((0.25, 0.32), (1.05, 0.32), (1.75, 0.3), (2.35, 0.32)), SHARDS, strict=True):
        c.path([(x + dx + px, y + dy + py) for px, py in pts], closed=True, fill=grey, width=0.9)


@figure("p2-04-film-backward", size=(FULL, 2.9), kind="story",
        alt="Four films, each with a first and a last picture. Film A: a glass of coloured water, then clear water with "
            "one drop of dye. Film B: an ice cube, then a puddle. Film C: a ball on a thread at the left, then at the "
            "right. Film D: broken pieces, then a whole cup.")
def film_backward(c):
    def ice(c, x, y, melted):
        c.segment((x + 0.15, y + 0.55), (x + W - 0.15, y + 0.55), color="muted", width=0.5, layer=BACK)
        cube(c, x + 0.75, y + 0.4, 1.1, 1.0 if melted else 0.0)
    films = (("A", glass, True, False), ("B", ice, False, True), ("C", swing, -1, 1), ("D", cup, False, True))
    for k, (name, draw, first, last) in enumerate(films):
        x = k * STEP
        c.text((x + W / 2, 2 * H + 1.45), name)
        for y, state in ((H + 0.75, first), (0, last)):
            c.path([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], closed=True, color="muted", width=0.6)
            draw(c, x, y, state)
        c.arrow((x + W / 2, H + 0.65), (x + W / 2, H + 0.1), color="muted")
    c.text((-0.25, H + 0.75 + H / 2), "first", pos="left", color="muted")
    c.text((-0.25, H / 2), "last", pos="left", color="muted")
