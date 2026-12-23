"""E1, Chapter 7, fig:bak-lab-dough-frames. The home lab in four pictures: mix, cut, stand, mark. No jar has a lid."""

from _e1_07 import CRUST, DOUGH, WATER, bubbles, dough, page

from chb.figlib import BACK, FILL, FULL, figure, tint

H = 2.05
WORDS = (("mix", "water at 40 °C"), ("cut", "two halves, one mass"), ("stand", "room and warm bath"), ("mark", "every 15 minutes"))


def lump(c, x, y, a, seed):
    """Half a lump of dough with its foot on y."""
    c.path([(x - a, y), (x - a, y + 0.55), (x - 0.7 * a, y + 0.85), (x + 0.7 * a, y + 0.85), (x + a, y + 0.55), (x + a, y)], closed=True, color=CRUST, width=0.8,
           fill=tint(DOUGH, 0.62), layer=FILL)
    bubbles(c, lambda p, q, r: abs(p - x) < a - 0.12 and y + 0.1 < q < y + 0.68, (x - a, y, x + a, y + 0.8), 5, (0.03, 0.05), seed, colour=CRUST)


def bowl(c, x, y, w, h, level):
    """An open bowl with warm water in it."""
    a, b = x - w / 2, x + w / 2
    c.path([(a + 0.1, y), (b - 0.1, y), (b, y + level), (a, y + level)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    c.path([(a - 0.05, y + h), (a + 0.1, y), (b - 0.1, y), (b + 0.05, y + h)], color="ink", width=1.1)


@figure("e1-07-lab-dough-frames", size=(FULL, H), kind="apparatus",
        alt="Four pictures. A box without a lid has a dough and a spoon in it. The dough is cut into two equal lumps. One open jar with dough stands on the table and one in an "
            "open bowl of warm water. At the end both doughs have risen, the warm one more, and there are marks beside the jars.")
def lab_dough_frames(c):
    page(c, FULL, H)
    for i, (a, b) in enumerate(WORDS):
        x = 0.1 + 3.36 * i
        c.segment((x, 1.3), (x + 3.15, 1.3), color="muted", width=1.1)
        c.text((x + 1.57, 0.85), f"{i + 1}  {a}")
        c.text((x + 1.57, 0.35), b, color="mutedtext")
    c.path([(0.45, 2.7), (0.5, 1.34), (2.85, 1.34), (2.9, 2.7)], width=1.2)
    lump(c, 1.7, 1.38, 0.85, 3)
    c.segment((2.0, 2.0), (2.75, 4.1), color="muted", width=2.4)
    lump(c, 4.25, 1.34, 0.6, 4)
    lump(c, 5.85, 1.34, 0.6, 7)
    c.segment((5.05, 1.4), (5.05, 3.0), color="muted", width=1.0, dash="dashed")
    for x, one, two in ((6.82, 0.8, 0.8), (10.18, 1.35, 1.95)):
        bowl(c, x + 2.15, 1.34, 1.85, 1.75, 1.3)
        dough(c, x + 0.6, 1.34, 0.95, 2.7, one, n=9, seed=5, r=(0.03, 0.07))
        dough(c, x + 2.15, 1.42, 0.95, 2.7, two, n=9 if two < 1 else 16, seed=8, r=(0.03, 0.09))
    for x, foot, top in ((10.18 + 1.15, 1.34, 1.35), (10.18 + 1.6, 1.42, 1.95)):
        for k in range(4):
            y = foot + 0.8 + (top - 0.8) * k / 3
            c.segment((x - 0.12 if x < 11.5 else x, y), (x if x < 11.5 else x + 0.16, y), color="#BE123C", width=1.0)
