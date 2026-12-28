"""T4, Chapter 4, check of Section 3. Three pieces of news and a window with four sides."""

from _t4_04 import FAR, FAST, FULL, GREY, RIGHT, STEEL, figure, page, panel, tint, words

H = 2.3


@figure("t4-04-check-close-a-side", size=(FULL, H), kind="drawing",
        alt="Left a window with four numbered sides: 1 on the left, 2 above, 3 on the right, 4 below. Right three cards with news. A: a new catalyst is as fast 50 kelvin lower. B: thick steel costs twice as much. C: the works wants 20 percent of ammonia and not 15.")
def way(c):
    page(c, FULL, H)
    c.polygon([(1.5, 1.4), (4.6, 2.4), (4.6, 4.6), (1.5, 4.6)], fill=tint(RIGHT, 0.75), color=RIGHT, width=2.0)
    words(c, 3.0, 3.6, "window", colour=RIGHT)
    for x, y, n, ink in ((1.1, 3.0, "1", FAST), (3.05, 4.95, "2", STEEL), (5.0, 3.5, "3", GREY), (3.15, 1.5, "4", FAR)):
        words(c, x, y, n, colour=ink)
    c.arrow((0.5, 0.75), (5.4, 0.75), width=1.0)
    words(c, 3.0, 0.35, "hotter", colour="mutedtext")
    c.arrow((0.5, 0.75), (0.5, 5.2), width=1.0)
    words(c, 0.3, 5.5, "more pressure", pos="right", colour="mutedtext")
    news = (("A", ["A new catalyst is as fast", "as the old one, 50 K lower."]), ("B", ["Thick steel costs", "twice as much."]), ("C", ["The works wants 20 percent", "of ammonia, not 15."]))
    for k, (name, lines) in enumerate(news):
        y = 4.0 - 1.9 * k
        panel(c, 6.4, y, 13.3, y + 1.7)
        words(c, 6.95, y + 0.85, name)
        words(c, 7.6, y + 0.85, lines, pos="right")
