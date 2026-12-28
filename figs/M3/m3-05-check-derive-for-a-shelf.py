"""M3, Chapter 5, fig:idx-check-shelf. A shelf with books: length and depth are fixed, the thickness is open."""

from _propmap import FULL, LOAD, METAL, RIGHT, WOOD, arrow, figure, page, say, tint


@figure("m3-05-check-derive-for-a-shelf", size=(FULL, 2.3), kind="drawing",
        alt="A shelf in a slanting view, held at both ends, with a row of books on it. The length and the depth are marked as fixed. The thickness carries a question mark.")
def shelf(c):
    page(c, FULL, 2.3)
    x0, x1, y, t, dx, dy = 1.6, 9.6, 2.2, 0.35, 1.5, 0.9
    c.polygon([(x0, y), (x1, y), (x1 + dx, y + dy), (x0 + dx, y + dy)], color=WOOD, width=1.0, fill=tint(WOOD, 0.8))
    c.polygon([(x0, y - t), (x1, y - t), (x1, y), (x0, y)], color=WOOD, width=1.0, fill=tint(WOOD, 0.6))
    c.polygon([(x1, y - t), (x1 + dx, y + dy - t), (x1 + dx, y + dy), (x1, y)], color=WOOD, width=1.0, fill=tint(WOOD, 0.45))
    x = 4.0
    for w, h, ink in ((0.35, 1.7, METAL), (0.5, 2.0, LOAD), (0.3, 1.5, RIGHT), (0.45, 1.85, METAL), (0.6, 2.1, RIGHT), (0.35, 1.6, LOAD), (0.5, 1.9, METAL), (0.4, 1.7, RIGHT)):
        c.polygon([(x, y + 0.45), (x + w, y + 0.45), (x + w, y + 0.45 + h), (x, y + 0.45 + h)], color="ink", width=0.8, fill=tint(ink, 0.7))
        x += w
    for x in (x0 + 0.3, x1 - 0.3):
        c.polygon([(x, y - t), (x - 0.25, y - t - 0.45), (x + 0.25, y - t - 0.45)], color="ink", width=0.8, fill="white")
    arrow(c, (x0, 0.95), (x1, 0.95), "ink", 0.9, both=True)
    say(c, 5.6, 0.6, "length: fixed")
    arrow(c, (x1 + 0.35, y - 0.15 - t), (x1 + dx + 0.3, y + dy - 0.2 - t), "ink", 0.9, both=True)
    say(c, 11.05, 1.85, "depth: fixed", pos="right")
    arrow(c, (1.3, y - t - 0.55), (1.3, y - t - 0.03), RIGHT, 1.2)
    arrow(c, (1.3, y + 0.55), (1.3, y + 0.03), RIGHT, 1.2)
    say(c, 0.95, y - t / 2, "?", color=RIGHT)
    say(c, 0.3, 3.35, "thickness:", "free", pos="right", color=RIGHT)
