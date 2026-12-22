"""F1, Chapter 7, fig:req-bottleneck. Two funnels in a row, in section: the narrow neck first, and the narrow neck second."""

from _f1_07 import A, B, C

from chb.figlib import FULL, figure, tint

WALL = 1.5
NARROW, WIDE = 0.12, 0.42      # half of the inner width of the neck


def funnel(c, x, y, neck, level, colour):
    """A funnel in section with its cone from y to y + 2.6 and a neck of 1.0 below; the liquid stands `level` above y."""
    top, h, stem = 2.3, 2.6, 1.0

    def half(z):
        return neck + (top - neck) * z / h

    w = tint(colour, 0.6)
    c.path([(x - neck, y - stem), (x + neck, y - stem), (x + neck, y), (x + half(level), y + level),
            (x - half(level), y + level), (x - neck, y)], closed=True, color=None, fill=w)
    c.segment((x - half(level), y + level), (x + half(level), y + level), color=colour, width=0.8)
    for s in (-1, 1):
        c.path([(x + s * top, y + h), (x + s * neck, y), (x + s * neck, y - stem)], width=WALL)


def stream(c, x, high, low, neck, colour):
    c.path([(x - neck, high), (x + neck, high), (x + 0.8 * neck, low), (x - 0.8 * neck, low)], closed=True, color=None, fill=tint(colour, 0.6))


def glass(c, x, y, level):
    c.path([(x - 1.5, y), (x + 1.5, y), (x + 1.5, y + level), (x - 1.5, y + level)], closed=True, color=None, fill=tint(C, 0.6))
    c.segment((x - 1.5, y + level), (x + 1.5, y + level), color=C, width=0.8)
    c.path([(x - 1.5, y + 2.3), (x - 1.5, y), (x + 1.5, y), (x + 1.5, y + 2.3)], width=WALL)


@figure("f1-07-bottleneck", size=(FULL, 3.6), kind="apparatus",
        alt="Two pairs of funnels in section, each pair above a glass. Left, the upper funnel has a narrow neck and is full, and the lower one with a wide neck "
            "is nearly empty. Right, the upper funnel has a wide neck and is nearly empty, and the lower one with a narrow neck is full.")
def bottleneck(c):
    for x, first, second, up, down, title in ((4.0, NARROW, WIDE, 2.1, 0.25, "narrow neck first"), (15.0, WIDE, NARROW, 0.4, 2.1, "narrow neck second")):
        thin = NARROW
        stream(c, x, 6.9, 3.8 + down, thin if first == NARROW else 0.3, A)
        stream(c, x, 2.8, -0.1, thin if second == NARROW else 0.16, B)
        glass(c, x, -1.0, 0.9)
        funnel(c, x, 7.9, first, up, A)
        funnel(c, x, 3.8, second, down, B)
        c.text((x, 11.3), title, pos="center")
        c.text((x + 2.7, 9.6), "A", pos="right", gap=0, color=A)
        c.text((x + 2.7, 5.5), "B", pos="right", gap=0, color=B)
        c.text((x + 2.7, 0.0), "C", pos="right", gap=0, color=C)
    c.text((7.6, 9.6), "waits", pos="right", gap=0, color="muted")
    c.text((18.6, 5.5), "waits", pos="right", gap=0, color="muted")
    c.view(-0.4, 20.4, -1.3, 11.8)
