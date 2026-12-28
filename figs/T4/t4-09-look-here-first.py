"""T4, Chapter 9, fig:crk-look-here-first. Ethene is a station: three stops on a line that goes down, with a jump at the second one."""

from _t4_09 import BACK, FULL, GOOD, GREY, SOOT, arrow, figure, math, page, says, small, tint, words

H = 2.7


@figure("t4-09-look-here-first", size=(FULL, H), kind="drawing",
        alt="A line of rails with three stops. The first is ethane. At the second, ethene and hydrogen, an arrow with a bar leaves the line down into a "
            "cooler. The rails go on and down to the last stop, soot and hydrogen, which nobody wants.")
def views(c):
    page(c, FULL, H)
    way = [(0.8, 4.7), (6.6, 4.7), (8.6, 4.55), (10.4, 3.3), (12.2, 2.44)]
    for d in (-0.09, 0.09):
        c.path([(x, y + d) for x, y in way], color=GREY, width=1.2, smooth=False, layer=BACK)
    for (x0, y0), (x1, y1) in zip(way, way[1:], strict=False):
        d = math.dist((x0, y0), (x1, y1))
        u, v = (x1 - x0) / d, (y1 - y0) / d
        for k in range(int(d / 0.4)):
            x, y = x0 + (0.2 + 0.4 * k) * u, y0 + (0.2 + 0.4 * k) * v
            c.segment((x + 0.2 * v, y - 0.2 * u), (x - 0.2 * v, y + 0.2 * u), color=GREY, width=1.0, layer=BACK)
    for x, y, name, ink in ((1.7, 4.7, "ethane", "#465B73"), (6.6, 4.7, "ethene and hydrogen", GOOD), (12.2, 2.44, "soot and hydrogen", SOOT)):
        c.circle((x, y), 0.24, fill=tint(ink, 0.5), color=ink, width=1.4, layer=3)
        words(c, x if ink != SOOT else 11.9, y + 1.45 if ink != SOOT else 1.0, name, colour=ink)
    small(c, 1.7, 5.55, "ethane", 0.17)
    small(c, 6.3, 5.55, "ethene", 0.17)
    small(c, 7.1, 5.55, "hydrogen", 0.17)
    small(c, 12.0, 1.5, "soot", 0.15)
    small(c, 12.7, 1.55, "hydrogen", 0.17)
    words(c, 4.2, 5.2, "tenths of a second")
    words(c, 11.1, 4.35, "a second or so", pos="center")
    arrow(c, [(6.6, 4.35), (6.6, 2.35)], colour=GOOD, width=2.0)
    words(c, 6.4, 3.4, "jump off here", pos="left", colour=GOOD)
    c.rounded_rect(5.0, 1.3, 8.2, 2.3, 0.12, fill=tint("#2F6FB0", 0.8), color="#2F6FB0", width=1.1)
    words(c, 6.6, 1.8, "a sudden cooler")
    words(c, 1.7, 3.95, "the start")
    says(c, 13.2, 0.3, "drawn without a scale")
