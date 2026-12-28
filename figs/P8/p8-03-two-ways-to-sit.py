from _p8_03 import EDGE, FILL, GREY, STRUT, WATER, WAX, area, ground, page, posts

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-two-ways-to-sit", size=(FULL, 1.95), kind="drawing",
        alt="Twice the same floor with posts. On the left the water has gone down into the valleys and touches the whole floor. On the right "
            "the water lies on the tops of the posts, and below it there is air in the valleys.")
def two_ways(c):
    page(c, FULL, 1.95)
    top, high, step = 2.2, 0.95, 0.95
    for x0, full in ((0.2, True), (7.1, False)):
        line = [(x0, top - high), *posts(x0 + 0.62, step, top, high, 6, 0.42), (x0 + 6.0, top - high)]
        ground(c, line, 0.85, WAX, "#7A5410", 0.6)
        if full:
            area(c, [*line, (x0 + 6.0, 4.2), (x0, 4.2)], WATER, 0.72, FILL)
        else:
            low = [(x0, top)]
            for i in range(5):
                a, b = x0 + 0.62 + i * step + 0.17, x0 + 0.62 + (i + 1) * step - 0.17
                low += [(a + (b - a) * k / 10, top - 0.10 * (1 - (2 * k / 10 - 1) ** 2)) for k in range(11)]
            low.append((x0 + 6.0, top))
            area(c, [*low, (x0 + 6.0, 4.2), (x0, 4.2)], WATER, 0.72, FILL)
            c.path(low, color=EDGE, width=1.4)
            c.text((x0 + 0.62 + 2.5 * step, top - 0.55), STRUT + "air", color=GREY)
        c.text((x0 + 3.0, 3.3), STRUT + "water")
        c.text((x0 + 3.0, 0.4), STRUT + ("the valleys are full" if full else "on the tops"))
