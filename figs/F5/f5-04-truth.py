"""F5, Chapter 4, Section 3: lengths, places, areas and colours, and which of them needs the zero."""

from _f5_04 import (
    BAD, CHOSEN, FINE, GOOD, LOST, ONE_HEAP, PAPER, RAW, STRUT, TWO_HEAPS, Axes, box, card, cross, lines, marks, math, mean, page, side, spread, tick, tint,
)

from chb.figlib import FULL, figure


@figure("f5-04-length-place-area", size=(FULL, 1.95), kind="graph",
        alt="The numbers 1 and 2 shown in four ways. As lengths, one bar is twice as long as the other. As places, two points stand at 1 and at 2 on an axis. As areas, one disc has twice the area of the other. As colours, one square is darker than the other, and nobody can say that it stands for twice as much.")
def length_place(c):
    page(c, FULL, 1.95)
    heads = ("two lengths", "two places", "two areas", "two colours")
    for k, words in enumerate(heads):
        x = 0.15 + 3.27 * k
        card(c, x, 0.2, x + 3.05, 4.75)
        c.text((x + 1.52, 4.35), STRUT + words, size=FINE)
    for x, h, v in ((1.05, 1.3, 1), (2.25, 2.6, 2)):
        box(c, x - 0.35, 1.0, x + 0.35, 1.0 + h, fill=tint(CHOSEN, 0.55), color=CHOSEN)
        c.text((x, 0.6), STRUT + str(v), size=FINE)
    c.segment((4.35, 1.0), (4.35, 3.75), width=1.0)
    for v in (0, 1, 2):
        y = 1.0 + 1.3 * v
        c.segment((4.35, y), (4.25, y), width=0.9)
        c.text((4.13, y), STRUT + str(v), pos="left", gap=0, size=FINE)
    for x, v in ((5.0, 1), (5.8, 2)):
        c.circle((x, 1.0 + 1.3 * v), 0.09, color=CHOSEN, fill=CHOSEN)
        c.text((x, 0.6), STRUT + str(v), size=FINE)
    for x, r, v in ((7.35, 0.5, 1), (8.75, 0.5 * math.sqrt(2), 2)):
        c.circle((x, 2.3), r, color=CHOSEN, width=1.0, fill=tint(CHOSEN, 0.55))
        c.text((x, 0.6), STRUT + str(v), size=FINE)
    for x, t, v in ((10.75, 0.7, 1), (12.1, 0.4, 2)):
        box(c, x - 0.5, 1.8, x + 0.5, 2.8, fill=tint(CHOSEN, t), color=None)
        c.text((x, 0.6), STRUT + str(v), size=FINE)


@figure("f5-04-lift-the-floor", size=(FULL, 2.2), kind="graph",
        alt="Two bars for 102 and 100 on an axis that begins at 95. The first bar is 1.4 times as long as the second, but the first number is only 1.02 times the second one.")
def lift(c):
    page(c, FULL, 2.2)
    a = Axes(c, (3.0, 0.95, 7.4, 4.9), (0, 2), (95, 102.8), (), marks(range(95, 103)), "", "speed, old = 100")
    for x, v, words, colour in ((0.55, 102, "new", CHOSEN), (1.45, 100, "old", RAW)):
        a.bar(x, v, 1.15, colour)
        c.text((a(x, 95)[0], 0.6), STRUT + words, size=FINE)
    lines(c, 8.2, 3.6, ["the bars: 7 to 5", "a factor of 1.4", "", "the numbers:", "a factor of 1.02"], size=FINE)


@figure("f5-04-points-need-no-zero", size=(FULL, 2.3), kind="graph",
        alt="Thirteen invented readings of the temperature of a room during one day. On an axis from 0 to 300 kelvin they lie on a flat line. On an axis from 18 to 24 degrees Celsius they rise from 19 in the morning to 22.5 in the afternoon and fall again.")
def points_no_zero(c):
    page(c, FULL, 2.3)
    hours = range(0, 25, 2)
    room = (19.6, 19.3, 19.1, 19.0, 19.6, 20.7, 21.6, 22.3, 22.5, 22.1, 21.3, 20.6, 20.0)
    a = Axes(c, (1.2, 1.2, 5.9, 4.8), (0, 24), (0, 330), marks((0, 12, 24)), marks((0, 100, 200, 300)), "hour of the day", "temperature in K")
    b = Axes(c, (8.1, 1.2, 12.8, 4.8), (0, 24), (18, 24), marks((0, 12, 24)), marks((18, 20, 22, 24)), "hour of the day", "temperature in °C")
    for h, t in zip(hours, room):
        a.dot(h, t + 273.15, open_=True)
        b.dot(h, t, open_=True)
    c.text((3.55, 2.4), STRUT + "nothing happens?", size=FINE, color=RAW)
    c.text((10.2, 1.7), STRUT + "invented", size=FINE, color=RAW, pos="right", gap=0)


def bars_and_points(c, groups, x0, step, w, axis):
    for k, (name, values) in enumerate(groups):
        x = x0 + step * k
        axis.bar(x, mean(values), w)
        axis.whisker(x, mean(values) - spread(values), mean(values) + spread(values))
        c.text((axis(x, 0)[0], axis.y0 - 0.35), STRUT + name, size=FINE)


@figure("f5-04-same-mean-same-spread", size=(FULL, 2.4), kind="graph",
        alt="Two invented groups with eight readings each. On the left they are two bars of the height 10 with the same line of plus and minus 2, and they look the same. On the right the readings are points: in group A they lie in one heap around 10, in group B in two heaps around 8 and 12 with nothing at 10.")
def same_mean(c):
    page(c, FULL, 2.4)
    groups = (("group A", ONE_HEAP), ("group B", TWO_HEAPS))
    a = Axes(c, (1.0, 0.95, 5.7, 5.2), (0, 2), (0, 15), (), marks((0, 5, 10, 15)), "", "reading in mg")
    bars_and_points(c, groups, 0.5, 1, 1.3, a)
    b = Axes(c, (7.7, 0.95, 12.8, 5.2), (0, 2), (0, 15), (), marks((0, 5, 10, 15)), "", "reading in mg")
    for k, (name, values) in enumerate(groups):
        for v, s in zip(values, side([round(v * 2.4) for v in values] if k else values)):
            b.dot(0.5 + k + 0.09 * s, v, open_=True, r=0.09)
        (p, y) = b(0.5 + k, 10)
        c.segment((p - 0.6, y), (p + 0.6, y), color=RAW, width=1.0)
        c.text((p, 0.6), STRUT + name, size=FINE)
    c.text((9.4, 1.4), STRUT + "invented", size=FINE, color=RAW, pos="right", gap=0)


@figure("f5-04-show-each-point", size=(FULL, 2.1), kind="graph",
        alt="Eight readings, 7, 8, 9, 10, 10, 11, 12 and 13, drawn twice. On the left all stand above each other, and only seven rings can be seen, because two readings are equal. On the right the two equal readings stand side by side, and all eight can be counted.")
def each_point(c):
    page(c, FULL, 2.1)
    for x0, apart, words, colour in ((1.1, 0, "7 rings for 8 readings", LOST), (7.6, 1, "8 rings for 8 readings", GOOD)):
        a = Axes(c, (x0, 0.6, x0 + 1.9, 4.5), (-1, 1), (6, 14), (), marks((6, 8, 10, 12, 14)), "", "reading in mg")
        for v, s in zip(ONE_HEAP, side(ONE_HEAP)):
            a.dot(0.26 * s * apart, v, open_=True, r=0.11)
        c.text((x0 + 2.2, 2.55), STRUT + words, size=FINE, pos="right", gap=0, color=colour)
    c.text((9.8, 1.0), STRUT + "invented", size=FINE, color=RAW, pos="right", gap=0)


@figure("f5-04-two-axes-one-story", size=(FULL, 2.3), kind="graph",
        alt="Two invented curves over ten years, one from 20 to 24 and one from 300 to 500, each with an axis of its own. On the left the axes are chosen so that the curves lie on each other. On the right the same curves have other axes, and one runs flat below the other.")
def two_axes(c):
    page(c, FULL, 2.3)
    years = range(11)
    one, two = [20 + 0.4 * k + 0.15 * math.sin(k) for k in years], [300 + 20 * k + 9 * math.sin(k + 1) for k in years]
    for x0, r1, r2, t1, t2 in ((1.1, (19, 25), (250, 550), (20, 22, 24), (300, 400, 500)), (8.0, (0, 30), (200, 520), (0, 10, 20, 30), (300, 400, 500))):
        a = Axes(c, (x0, 1.15, x0 + 3.8, 4.7), (0, 10), r1, marks((0, 5, 10)), marks(t1), "year of the study")
        b = Axes(c, (x0, 1.15, x0 + 3.8, 4.7), (0, 10), r2, arrows=False)
        c.segment((x0 + 3.8, 1.15), (x0 + 3.8, 4.95), width=1.0, color=LOST)
        for v in t2:
            y = b(0, v)[1]
            c.segment((x0 + 3.8, y), (x0 + 3.9, y), width=0.9, color=LOST)
            c.text((x0 + 3.98, y), STRUT + str(v), pos="right", gap=0, size=FINE, color=LOST)
        a.line(list(zip(years, one)))
        b.line(list(zip(years, two)), color=LOST, dash="dashed")
        c.text((x0 - 0.1, 5.3), STRUT + "M", size=FINE, color=CHOSEN)
        c.text((x0 + 3.8, 5.3), STRUT + "N", size=FINE, color=LOST)


@figure("f5-04-pie-against-points", size=(FULL, 2.15), kind="graph",
        alt="Five invented shares, 23, 21, 20, 19 and 17 percent, as a pie and as points on a line. In the pie the five pieces look alike. On the line from 0 to 25 percent their order can be read at once.")
def pie(c):
    page(c, FULL, 2.15)
    shares = (("A", 20), ("B", 17), ("C", 23), ("D", 19), ("E", 21))
    assert sum(s for _, s in shares) == 100
    x, y, r, at = 2.9, 2.6, 2.05, 90.0
    for k, (name, s) in enumerate(shares):
        end = at - 3.6 * s
        arc = [(x + r * math.cos(math.radians(at + (end - at) * i / 40)), y + r * math.sin(math.radians(at + (end - at) * i / 40))) for i in range(41)]
        c.polygon([(x, y), *arc], fill=tint(CHOSEN, (0.45, 0.8, 0.6, 0.88, 0.7)[k]), color="ink", width=0.9)
        m = math.radians((at + end) / 2)
        c.text((x + 1.35 * math.cos(m), y + 1.35 * math.sin(m)), STRUT + name)
        at = end
    a = Axes(c, (7.2, 1.15, 12.5, 4.9), (0, 25), (0, 5), marks((0, 5, 10, 15, 20, 25)), (), "share in percent")
    for k, (name, s) in enumerate(sorted(shares, key=lambda q: q[1])):
        (p, q) = a(s, k + 0.5)
        c.segment((7.2, q), (p, q), color=RAW, width=0.6, dash="dotted")
        a.dot(s, k + 0.5, r=0.09, open_=True)
        c.text((6.95, q), STRUT + name, pos="left", gap=0)


@figure("f5-04-area-that-shouts", size=(FULL, 2.0), kind="drawing",
        alt="Two drops for 10 and 20 litres. The second drop is twice as wide and twice as high, so its area is four times as large. Beside them stands a drop that is 1.41 times as wide, and its area is twice that of the first.")
def area(c):
    page(c, FULL, 2.0)

    def drop(x, y, s, colour):
        edge = 90 - math.degrees(math.acos(0.5 / 1.05))      # the straight sides touch the round part here
        pts = [(x, y + 1.05 * s)]
        for k in range(61):
            t = math.radians(edge - (180 + 2 * edge) * k / 60)
            pts.append((x + 0.5 * s * math.cos(t), y + 0.5 * s * math.sin(t)))
        c.polygon(pts, fill=tint(colour, 0.6), color=colour, width=1.2)

    for x, s, words, colour in ((1.3, 1.15, ("10 L", "area 1"), CHOSEN), (4.7, 2.3, ("20 L", "area 4"), BAD), (10.0, 1.15 * math.sqrt(2), ("20 L", "area 2"), GOOD)):
        drop(x, 1.15 + 0.5 * s, s, colour)
        c.text((x, 0.78), STRUT + words[0], size=FINE)
        c.text((x, 0.35), STRUT + words[1], size=FINE, color=colour)
    cross(c, 6.6, 1.4)
    tick(c, 11.4, 1.4)


@figure("f5-04-check-which-plot", size=(FULL, 2.2), kind="graph",
        alt="A table with three groups, five invented readings in each: P 4.1, 4.4, 4.6, 4.9 and 5.0; Q 3.0, 3.2, 3.1, 3.3 and 6.4; R 5.2, 5.6, 5.5, 5.9 and 5.8. Beside it are three small plots. One has three bars with a line at the end, two has a point for each reading, three has a pie with three pieces.")
def which(c):
    page(c, FULL, 2.2)
    groups = (("P", (4.1, 4.4, 4.6, 4.9, 5.0)), ("Q", (3.0, 3.2, 3.1, 3.3, 6.4)), ("R", (5.2, 5.6, 5.5, 5.9, 5.8)))
    card(c, 0.2, 0.7, 3.4, 4.9, fill=PAPER)
    for k, (name, values) in enumerate(groups):
        c.text((0.85 + 0.95 * k, 4.5), STRUT + r"\textbf{" + name + "}")
        for i, v in enumerate(values):
            c.text((0.85 + 0.95 * k, 3.75 - 0.62 * i), STRUT + f"{v:.1f}", size=FINE)
    c.segment((0.4, 4.15), (3.2, 4.15), width=0.8)
    for x0, name in ((4.35, "1"), (7.75, "2")):
        a = Axes(c, (x0, 1.15, x0 + 2.5, 4.4), (0, 3), (0, 7), (), marks((0, 2, 4, 6)))
        for k, (g, values) in enumerate(groups):
            if name == "1":
                a.bar(k + 0.5, mean(values), 0.5)
                a.whisker(k + 0.5, mean(values) - spread(values), mean(values) + spread(values), w=0.1)
            else:
                for i, v in enumerate(values):
                    a.dot(k + 0.5 + 0.13 * ((i * 2) % 5 - 2) / 2, v, open_=True, r=0.07)
            c.text((a(k + 0.5, 0)[0], 0.8), STRUT + g, size=FINE)
        c.text((x0 + 1.25, 4.95), STRUT + r"\textbf{" + name + "}")
    x, y, r, at, total = 12.05, 2.75, 1.0, 90.0, sum(mean(v) for _, v in groups)
    for k, (g, values) in enumerate(groups):
        end = at - 360 * mean(values) / total
        arc = [(x + r * math.cos(math.radians(at + (end - at) * i / 40)), y + r * math.sin(math.radians(at + (end - at) * i / 40))) for i in range(41)]
        c.polygon([(x, y), *arc], fill=tint(CHOSEN, (0.45, 0.8, 0.62)[k]), color="ink", width=0.9)
        m = math.radians((at + end) / 2)
        c.text((x + 0.6 * math.cos(m), y + 0.6 * math.sin(m)), STRUT + g, size=FINE)
        at = end
    c.text((12.05, 4.95), STRUT + r"\textbf{3}")
