"""T1, Chapter 9, opening. Two houses on a frosty morning: a thick cloud and a thin veil."""

from _t1_09 import BACK, FULL, GREY, METAL, WATER, cloud, figure, page, rect, tint, words

H = 2.65
def house(c, x, wall):
    """A house with snow on its roof, with the lower left corner at (x, 0.55). Gives the mouth of its chimney."""
    y, w, h = 0.55, 3.4, 1.7
    rect(c, x + 2.3, y + h + 0.3, x + 2.72, y + h + 1.75, fill=tint(METAL, 0.3))
    c.path([(x - 0.3, y + h), (x + w + 0.3, y + h), (x + w / 2, y + h + 1.35)], closed=True, width=1.1, fill=tint("#8A5A44", 0.4))
    c.path([(x - 0.3, y + h), (x + w / 2, y + h + 1.35), (x + w + 0.3, y + h), (x + w / 2, y + h + 1.12)], closed=True, width=0.8, fill="white")
    rect(c, x, y, x + w, y + h, width=1.1, fill=tint(wall, 0.75))
    for k in (0.35, 2.35):
        rect(c, x + k, y + 0.65, x + k + 0.7, y + 1.3, width=0.9, fill=tint("#F59F00", 0.45))
        c.segment((x + k + 0.35, y + 0.65), (x + k + 0.35, y + 1.3), width=0.7)
    rect(c, x + 1.4, y, x + 2.0, y + 1.15, width=0.9, fill=tint("#8A5A44", 0.3))
    return x + 2.51, y + h + 1.75


@figure("t1-09-opening-two-chimneys", size=(FULL, H), kind="drawing",
        alt="Two houses side by side on a frosty morning at minus five degrees Celsius. Over the chimney of the left house stands a thick white cloud that begins at the mouth of the chimney. Over the chimney of the right house there is only a thin veil, and it begins a little above the chimney.")
def way(c):
    page(c, FULL, H)
    rect(c, 0.1, 0.1, 13.36, 6.6, colour=None, fill=tint(WATER, 0.86), layer=BACK)
    rect(c, 0.1, 0.1, 13.36, 0.55, colour=None, fill="white")
    c.segment((0.1, 0.55), (13.36, 0.55), color=GREY, width=0.9)
    a = house(c, 1.3, "#C9A66B")
    b = house(c, 8.2, "#8FA58B")
    cloud(c, *a, ((0.05, 0.25, 0.3), (0.3, 0.65, 0.42), (0.75, 1.15, 0.55), (1.35, 1.3, 0.6), (1.95, 1.55, 0.6), (2.55, 1.6, 0.5)), share=0.97)
    for k, (dx, dy, r) in enumerate(((0.25, 0.75, 0.13), (0.45, 1.0, 0.17), (0.75, 1.2, 0.17), (1.05, 1.32, 0.13))):
        c.circle((b[0] + dx, b[1] + dy), r, color=tint(GREY, 0.6), width=0.6, fill=tint(WATER, 0.95))
    words(c, 9.0, 6.05, "−5 °C", colour=WATER)
