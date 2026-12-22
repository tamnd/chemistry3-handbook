"""F2, Chapter 5, fig:mak-never-into-the-bottle. The pipette in the stock bottle, and the pipette in a small beaker with the bottle closed."""

from _f2_04_pipette import outline, pipette
from _f2_05 import DEEP, GOOD, PUSH, STEEL, WATER, tint

from chb.figlib import FULL, figure

SHAPE = outline(r=0.26, bulb=0.7, low=6.4, body=4.0, high=4.0)


def body(c, x, w, h, level, open_):
    """The stock bottle in section, with its label."""
    n, s = 0.27 * w, 0.72 * h
    wall = [(x - n, h), (x - n, s + 0.9), (x - w / 2, s - 0.3), (x - w / 2, 0), (x + w / 2, 0), (x + w / 2, s - 0.3), (x + n, s + 0.9), (x + n, h)]
    c.path([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, level), (x - w / 2, level)], closed=True, color=None, fill=DEEP)
    c.segment((x - w / 2, level), (x + w / 2, level), color=WATER, width=0.8)
    c.path(wall, width=1.1)
    if not open_:
        c.rounded_rect(x - n - 0.2, h - 0.5, x + n + 0.2, h + 0.9, 0.12, fill=tint(STEEL, 0.4), width=0.8)


def words(c, x, y, w):
    c.rounded_rect(x - w / 2, y, x + w / 2, y + 2.3, 0.12, fill="white", color=STEEL, width=0.7)
    c.text((x, y + 1.6), "stock", size="footnotesize", gap=0)
    c.text((x, y + 0.65), "0.150 mol/L", size="footnotesize", gap=0)


@figure("f2-05-never-into-the-bottle", size=(FULL, 2.8), panels=2, kind="apparatus",
        alt="Two ways to take a portion of the stock. On the left a wet pipette stands in the open bottle, with a cross. On the right the bottle is closed, a small beaker holds a portion, "
            "and the pipette stands in the beaker, with a tick.")
def never(a, b):
    for c, cap in ((a, "into the bottle"), (b, "into a small beaker")):
        c.view(-8.4, 8.4, -0.6, 17.4)
        c.caption = cap
    body(a, 0, 6.0, 10.0, 3.0, True)
    pipette(a, (0.0, 0.6), level=2.4, mark=13.4, shape=SHAPE)
    for z, s in ((5.4, 1), (6.6, -1), (4.4, -1)):                         # drops of water on the outside of the pipette
        a.circle((0.42 * s, z), 0.17, fill=tint(PUSH, 0.4), color=PUSH, width=0.5)
    a.path([(3.6, 13.2), (0.75, 6.8)], color=PUSH, width=0.9, arrow="->")
    a.text((3.7, 13.4), "water on it", pos="right", gap=1)
    for e in (1, -1):
        a.segment((-6.6, 7.6 - 0.8 * e), (-5.0, 7.6 + 0.8 * e), color=PUSH, width=2.0)
    a.text((3.3, 1.5), "the stock", pos="right", gap=2)
    a.text((3.3, 0.6), "is changed", pos="right", gap=2)
    body(b, -4.4, 6.0, 10.0, 2.7, False)
    words(b, -4.4, 3.2, 5.2)
    b.path([(1.6, 0), (6.0, 0), (6.0, 2.3), (1.6, 2.3)], closed=True, color=None, fill=DEEP)
    b.segment((1.6, 2.3), (6.0, 2.3), color=WATER, width=0.8)
    b.path([(1.35, 4.6), (1.6, 4.3), (1.6, 0), (6.0, 0), (6.0, 4.6)], width=1.0)
    pipette(b, (3.8, 0.6), level=2.0, mark=13.4, shape=SHAPE)
    b.path([(6.4, 7.4), (6.9, 6.7), (7.9, 8.6)], color=GOOD, width=2.0)
