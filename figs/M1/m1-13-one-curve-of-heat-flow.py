"""M1, Chapter 13, fig:hrd-one-curve-of-heat-flow. The heat-flow curve of PET with measured temperatures and areas."""

from _m1_13 import COLD, HOT, area, flow, graph, lines, page, tint, words

from chb.figlib import FULL, figure


CURVE = flow(step=(75.2, 0.4), cold=(133.2, 27.6, 5, 4.5), melt=(248.2, 31.8, 8.5, 4.5))
PLAIN = flow(step=(75.2, 0.4))
assert abs(area(CURVE, PLAIN, 180, 275) - 31.8) < 0.3 and abs(area(CURVE, PLAIN, 90, 180) + 27.6) < 0.3
assert [round(100 * a / 140.1, 1) for a in (31.8, 27.6)] == [22.7, 19.7]


@figure("m1-13-one-curve-of-heat-flow", size=(FULL, 2.9), kind="graph",
        alt="Heat flow against the temperature from 40 to 280 degrees Celsius. The line is level, goes up a small step at 75, has a peak downwards at 133 with the area 27.6 joules per gram, "
            "and a peak upwards at 248 with the area 31.8 joules per gram.")
def one(c):
    page(c, FULL, 2.9)
    f = graph(c, (40, 280), (-0.4, 0.62), (0.8, 1.3, 13.3, 6.5), [50, 100, 150, 200, 250], [], "temperature, °C", "heat into the sample", down=0.95)
    for a, b, colour in ((112, 152, COLD), (215, 266, HOT)):
        t = [a + (b - a) * k / 80 for k in range(81)]
        c.polygon([f(p, CURVE(p)) for p in t] + [f(p, PLAIN(p)) for p in reversed(t)], fill=tint(colour, 0.75), color=None)
    f.curve(CURVE, 40, 280, color="ink", width=1.6, n=500)
    x, y = f(75.2, 0.16)
    c.arrow((x, y + 1.1), (x, y + 0.25), color="muted")
    lines(c, x, y + 1.75, ["step near 75 °C", "glass transition"])
    x, y = f(133.2, -0.24)
    lines(c, x - 2.0, y - 0.05, ["crystals form", "133 °C"], COLD)
    words(c, x + 1.9, y - 0.05, "27.6 J/g out", COLD)
    x, y = f(248.2, 0.5)
    lines(c, x - 2.1, y, ["crystals melt", "248 °C"], HOT)
    words(c, x - 2.35, y - 0.95, "31.8 J/g in", HOT)
