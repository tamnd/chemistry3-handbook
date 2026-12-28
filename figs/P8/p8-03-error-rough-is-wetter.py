from _p8_03 import EDGE, FILL, GLASS, GREY, METAL, STRUT, WATER, WAX, area, cap, cos, foot, ground, math, page, posts

from chb.figlib import FULL, MARK, figure

COLOURS = "real"


@figure("p8-03-error-rough-is-wetter", size=(FULL, 2.1), kind="drawing",
        alt="Left, a flat drop on hills of glass. The water has filled the valleys below it, and the angle that is seen is 26 degrees. Right, a "
            "drop of the same volume on the same hills of wax. It is nearly a ball with 154 degrees and lies on the tops, with air below.")
def rough(c):
    page(c, FULL, 2.1)
    y, high, step = 1.7, 0.42, 0.3
    v = 3.2
    for x0, wet, colour, edge in ((0.2, True, GLASS, METAL), (7.3, False, WAX, "#7A5410")):
        x = x0 + 2.9
        n = 19
        line = [(x0, y - high), *posts(x0 + 0.2, step, y, high, n, 0.15), (x0 + 5.8, y - high)]
        th = math.degrees(math.acos(1.8 * cos(60))) if wet else math.degrees(math.acos(0.1 * (1 + cos(90)) - 1))
        w = foot(v, th)
        if wet:
            area(c, [(x - w / 2, y - high), (x + w / 2, y - high), (x + w / 2, y), (x - w / 2, y)], WATER, 0.6, FILL)
        pts = cap(x, y, w, th)
        area(c, pts, WATER, 0.6, FILL)
        c.path(pts, color=EDGE, width=1.6, layer=MARK)
        ground(c, line, y - high - 0.3, colour, edge, 0.6, width=0.9)
        c.text((x, 0.35), STRUT + ("hills of glass: wetter" if wet else "hills of wax: drier"))
        c.text((x, pts[45][1] + 0.4) if wet else (x + 1.2, y + 0.9), STRUT + f"seen: {th:.0f}°", pos="center" if wet else "right", color=GREY)
