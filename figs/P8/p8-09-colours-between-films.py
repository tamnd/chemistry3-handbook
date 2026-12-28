"""P8, Chapter 9: light through two crossed films, with water and with a stack of sheets between them."""

from _p8_09 import BACK, FULL, GREY, OIL, REPEL, WATER, bead, figure, page, tint, turn, words

LAMP = tint(OIL, 0.25)


def film(c, x, y, tilt):
    """A polarising film, seen a little from the side, with the direction that it lets through as lines."""
    pts = [(x - 0.32, y - 1.1), (x + 0.32, y - 0.75), (x + 0.32, y + 1.1), (x - 0.32, y + 0.75)]
    c.path(pts, closed=True, color="ink", width=1.0, fill=tint(GREY, 0.75))
    for k in range(1, 5):
        if tilt == "up":
            u = -0.32 + 0.128 * k
            c.segment((x + u, y - 1.1 + 0.547 * (u + 0.32) + 0.05), (x + u, y + 0.75 + 0.547 * (u + 0.32) - 0.05), color=GREY, width=1.0)
        else:
            v = -1.1 + 0.37 * k
            c.segment((x - 0.29, y + v + 0.02), (x + 0.29, y + v + 0.33), color=GREY, width=1.0)


def beam(c, x0, x1, y, light=True, wave=None):
    c.path([(x0, y - 0.13), (x1, y - 0.13), (x1, y + 0.13), (x0, y + 0.13)], closed=True, color=None, fill=LAMP if light else tint(GREY, 0.6), layer=BACK)
    if wave is not None:
        m = (x0 + x1) / 2
        c.path([turn((m, y), wave, 0, -0.42), turn((m, y), wave, 0, 0.42)], arrow="<->", color=REPEL, width=1.6)


@figure("p8-09-colours-between-films", size=(FULL, 2.75), kind="drawing",
        alt="Two rows. In each one light goes from a lamp through a film, a sample and a second film that is turned by a right angle. In the upper "
            "row the sample is water with balls, the swing of the light stays upright, and the eye sees dark. In the lower row it is a "
            "stack of sheets, the swing comes out turned, and a part of the light gets to the eye.")
def colours(c):
    page(c, FULL, 2.75)
    for y, what in ((4.65, "balls"), (1.75, "sheets")):
        c.circle((0.75, y), 0.4, color="ink", width=1.0, fill=LAMP)
        beam(c, 1.15, 2.95, y, wave=None)
        film(c, 3.2, y, "up")
        beam(c, 3.5, 5.4, y, wave=0)
        c.rounded_rect(5.4, y - 0.95, 7.5, y + 0.95, 0.08, color="ink", width=1.0, fill=tint(WATER, 0.8))
        if what == "balls":
            for i in range(5):
                for j in range(4):
                    bead(c, (5.65 + 0.4 * i, y - 0.6 + 0.4 * j), 0.11)
            beam(c, 7.5, 9.5, y, wave=0)
        else:
            for k in range(-3, 4):
                p = (6.45 + 0.235 * k, y)
                half = 0.76
                c.segment(turn(p, 0, 0.18, -half), turn(p, 0, -0.18, half), color="#B3193A", width=4.4)
                c.segment(turn(p, 0, 0.18, -half), turn(p, 0, -0.18, half), color=tint(OIL, 0.35), width=2.2)
            beam(c, 7.5, 9.5, y, wave=-50)
        film(c, 9.75, y, "across")
        if what == "sheets":
            beam(c, 10.05, 11.2, y)
        c.circle((11.75, y), 0.5, color="ink", width=1.4, fill=tint(OIL, 0.25) if what == "sheets" else "#30343A")
        words(c, 12.9, y, "light" if what == "sheets" else "dark")
        words(c, 6.45, y - 1.28, "water, or a pile of balls" if what == "balls" else "a stack of sheets")
    words(c, 0.75, 6.35, "lamp", pos="center")
    words(c, 3.2, 6.35, "film 1")
    words(c, 9.75, 6.35, "film 2, turned")
    words(c, 11.75, 5.6, "you see")
    words(c, 4.45, 5.5, "swing", colour=REPEL)
