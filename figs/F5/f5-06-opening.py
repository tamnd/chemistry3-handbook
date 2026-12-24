"""F5, Chapter 6, opening: one small peak with two floors, and a chromatogram in three views."""

from _f5_06 import (CHOSEN, FILL, FULL, GOOD, INK, LARGE_ONE, LOST, RAW, SMALL_ONE, STRUT, Plot, add, area, bell, card, figure, line, np, page, tint)

SIGNAL = add(LARGE_ONE, SMALL_ONE)
STRAIGHT = line(9.2, SIGNAL(9.2), 10.8, SIGNAL(10.8))


@figure("f5-06-opening-two-floors", size=(FULL, 2.45), kind="graph",
        alt="Two screens with the same record from 8.6 to 11.4 minutes: a falling tail with a small peak at 10 minutes. On the left the line under the peak is straight from 9.2 to 10.8 minutes, and the "
            "area is 0.41. On the right the line hangs down like the tail, and the area is 1.0.")
def opening(c):
    page(c, FULL, 2.45)
    for x, floor, words in ((0.15, STRAIGHT, "0.41"), (6.9, LARGE_ONE, "1.0")):
        value = area(SIGNAL, 9.2, 10.8, floor)
        assert f"{value:.{len(words) - 2}f}" == words
        card(c, x, 0.12, x + 6.4, 6.05, color=INK, fill="white", width=1.6, r=0.25)
        p = Plot(c, (x + 0.8, 1.2, x + 6.1, 5.35), (8.6, 11.4), (0, 5.5))
        p.fill(SIGNAL, floor, 9.2, 10.8, CHOSEN, 0.6)
        p.axes((9, 10, 11), (0, 2, 4), "time in min", "signal in mV")
        p.curve(SIGNAL)
        p.curve(floor, 9.2, 10.8, color=CHOSEN, width=1.7)
        p.dots((9.2, 10.8), (SIGNAL(9.2), SIGNAL(10.8)), r=2.0, color=CHOSEN)
        c.text((x + 4.35, 4.75), STRUT + "area", size="large")
        c.text((x + 4.35, 4.1), STRUT + words, size="LARGE", color=CHOSEN)


def ball(c, x, y, kind, r=0.115):
    if kind == 0:
        c.circle((x, y), r, n=24, color=None, fill=CHOSEN)
    elif kind == 1:
        c.circle((x, y), r, n=24, color=LOST, width=1.5, fill="white")
    else:
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], color=None, fill=GOOD)


@figure("f5-06-three-views-chromatogram", size=(FULL, 2.45), kind="three-views",
        alt="Three views of one chromatogram. In the lab: an upright column with three bands of colour, the fastest at the bottom. The molecules: three kinds of molecules between grains; one kind is mostly free, one "
            "holds on often, one sits on the grains most of the time. On paper: a trace with three peaks and the areas 30, 50 and 20.")
def views(c):
    page(c, FULL, 2.45)
    for x, words in ((1.45, "in the lab"), (5.35, "the molecules"), (10.5, "on paper")):
        c.text((x, 5.85), STRUT + words)
    # the column
    c.polygon([(0.95, 0.95), (1.95, 0.95), (1.95, 5.1), (0.95, 5.1)], color=None, fill=tint(RAW, 0.85), layer=FILL)
    for y, h, col in ((1.55, 0.32, CHOSEN), (2.75, 0.42, LOST), (3.95, 0.5, GOOD)):
        for k in range(9):
            t = (k - 4) / 4.5
            c.polygon([(0.95, y + h * t - h / 9), (1.95, y + h * t - h / 9), (1.95, y + h * t + h / 9), (0.95, y + h * t + h / 9)], color=None,
                      fill=tint(col, 0.25 + 0.55 * abs(t)), layer=FILL)
    c.path([(0.95, 5.5), (0.95, 0.95), (1.35, 0.6), (1.35, 0.3)], color=INK, width=1.2)
    c.path([(1.95, 5.5), (1.95, 0.95), (1.55, 0.6), (1.55, 0.3)], color=INK, width=1.2)
    c.arrow((2.4, 4.6), (2.4, 3.6), color=RAW, width=1.3)
    # grains and molecules
    c.polygon([(3.2, 0.45), (7.5, 0.45), (7.5, 5.4), (3.2, 5.4)], color="muted", width=0.8, fill="white", layer=FILL)
    grains = ((3.95, 4.6), (5.4, 4.75), (6.8, 4.45), (4.65, 3.35), (6.1, 3.2), (3.95, 2.0), (5.35, 1.85), (6.8, 1.9))
    for gx, gy in grains:
        c.circle((gx, gy), 0.5, n=40, color="muted", width=0.9, fill=tint(RAW, 0.8))
    held = ((0, 200, 2), (0, 330, 2), (1, 260, 2), (1, 20, 2), (2, 170, 2), (1, 150, 1), (3, 80, 2), (3, 200, 1), (4, 10, 1), (4, 130, 1), (5, 60, 1), (6, 330, 1))
    for g, deg, kind in held:
        a = np.radians(deg)
        ball(c, grains[g][0] + 0.615 * np.cos(a), grains[g][1] + 0.615 * np.sin(a), kind)
    for px, py, kind in ((3.6, 1.05, 0), (4.6, 1.2, 0), (6.05, 1.05, 0), (7.1, 1.05, 0), (5.45, 0.8, 0), (6.1, 2.35, 0), (4.6, 2.5, 1), (3.55, 3.0, 1), (6.1, 4.05, 2)):
        ball(c, px, py, kind)
    c.arrow((7.85, 4.6), (7.85, 3.6), color=RAW, width=1.3)
    # the trace
    parts = ((30, 3.0, 0.3, CHOSEN), (50, 5.6, 0.5, LOST), (20, 9.0, 0.75, GOOD))
    p = Plot(c, (8.7, 1.2, 13.3, 4.9), (0, 12), (0, 46))
    shapes = [bell(a / (2.5066 * w), t, w) for a, t, w, _ in parts]
    for (a, t, w, col), f in zip(parts, shapes, strict=True):
        p.fill(f, None, t - 3.5 * w, t + 3.5 * w, col, 0.72)
        assert abs(area(f, 0, 14) - a) < 0.01
        p.text(t, f(t) + 4, str(a), color=col)
    p.curve(add(*shapes))
    p.axes((0, 5, 10), (), "time in min", "signal")
