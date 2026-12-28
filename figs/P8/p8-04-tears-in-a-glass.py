from _p8_04 import ATTRACT, BACK, EDGE, FILL, FULL, GLASS, GREY, HEAD, MAIN, METAL, REPEL, figure, math, page, smooth, tint, words

COLOURS = "real"
WINE = tint(HEAD, 0.35)
FILM = tint(HEAD, 0.72)


@figure("p8-04-tears-in-a-glass", size=(FULL, 3.0), kind="drawing",
        alt="Left, a glass of wine from the front. Above the wine a thin film covers the wall. It ends in a thicker ridge, and four tears hang "
            "from the ridge. Right, the wall cut from the side: wine below, a thin film that climbs the wall, and a thick ridge on top. "
            "Alcohol dries away from the film. An arrow up shows the pull, and an arrow down shows a tear that runs back.")
def tears(c):
    page(c, FULL, 3.0)
    m = 2.9

    def half(y):                                             # half of the width of the glass at the height y
        return 1.95 * math.sin(math.pi * (0.5 + 0.36 * (y - 3.6) / 3.0)) ** 0.8 if y > 3.6 else 1.95 * math.sqrt(max(0.0, 1 - ((3.6 - y) / 2.5) ** 2))

    def wall(y0, y1, n=40):
        ys = [y0 + (y1 - y0) * i / n for i in range(n + 1)]
        return [(m - half(y), y) for y in reversed(ys)] + [(m + half(y), y) for y in ys]

    c.path(wall(1.1, 3.4), closed=True, color=None, fill=WINE, layer=BACK)
    c.path(wall(3.4, 5.3), closed=True, color=None, fill=FILM, layer=BACK)
    c.path(wall(1.1, 7.1), color=METAL, width=1.4, layer=MAIN)
    c.path([(m - 0.08, 1.1), (m - 0.08, 0.35), (m - 1.0, 0.2), (m + 1.0, 0.2), (m + 0.08, 0.35), (m + 0.08, 1.1)], closed=True, color=METAL, width=1.1,
           fill=tint(GLASS, 0.6), layer=MAIN)
    w = half(5.3)
    c.path([(m - w, 5.42), (m + w, 5.42), (m + w, 5.16), (m - w, 5.16)], closed=True, color=None, fill=WINE, layer=FILL)
    for x, d in ((-1.25, 0.8), (-0.45, 1.25), (0.35, 0.65), (1.15, 1.05)):
        c.path(smooth([(m + x - 0.16, 5.2), (m + x - 0.07, 5.1 - 0.5 * d), (m + x - 0.13, 5.2 - d), (m + x, 5.05 - d), (m + x + 0.13, 5.2 - d),
                       (m + x + 0.07, 5.1 - 0.5 * d), (m + x + 0.16, 5.2)]), closed=True, color=None, fill=WINE, layer=FILL)
    words(c, m, 2.4, "wine", colour="ink")
    words(c, 5.0, 5.3, "ridge", pos="right")
    words(c, 5.0, 4.4, "tears", pos="right")
    words(c, 5.0, 3.7, "film", pos="right")
    for y, x in ((5.3, m + half(5.3) - 0.1), (4.4, m + 1.3), (3.7, m + 1.75)):
        c.segment((4.95, y), (x, y), color=GREY, width=0.7)

    a = 8.6                                                  # the inner face of the wall in the cut
    c.path([(a - 0.55, 0.3), (a, 0.3), (a, 7.1), (a - 0.55, 7.1)], closed=True, color=METAL, width=1.0, fill=tint(GLASS, 0.6), layer=BACK)
    top = smooth([(13.2, 1.5), (11.2, 1.52), (9.9, 1.72), (9.25, 2.3), (9.0, 3.2), (8.95, 4.4)]) \
        + smooth([(8.95, 4.4), (9.05, 4.85), (9.4, 5.2), (9.38, 5.65), (9.0, 5.95), (a, 6.0)])
    c.path([(13.2, 0.3), *top, (a, 0.3)], closed=True, color=None, fill=tint(HEAD, 0.6), layer=BACK)
    c.path(top, color=HEAD, width=1.6, layer=MAIN)
    words(c, 11.4, 0.85, "wine")
    words(c, a - 0.75, 3.6, "glass", pos="left")
    c.arrow((9.65, 2.4), (9.35, 4.3), color=ATTRACT, width=2.4)
    for y in (3.3, 3.9, 4.5):
        c.arrow((9.7, y), (10.35, y + 0.2), color=GREY, width=1.0)
    words(c, 10.5, 4.1, "alcohol dries", pos="right", colour=GREY)
    words(c, 10.5, 3.65, "away first", pos="right", colour=GREY)
    words(c, 9.85, 2.75, "more tension above:", pos="right", colour=ATTRACT)
    words(c, 9.85, 2.3, "the film is pulled up", pos="right", colour=ATTRACT)
    c.arrow((9.75, 5.9), (9.75, 5.1), color=REPEL, width=2.0)
    words(c, 9.95, 5.75, "the ridge gets heavy", pos="right", colour=REPEL)
    words(c, 9.95, 5.3, "and runs down", pos="right", colour=REPEL)
    words(c, 9.95, 6.6, "cut through the wall", pos="right", colour=EDGE)
