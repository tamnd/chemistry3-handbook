"""T1, Chapter 6, Section 4. A day in a room. The temperature and the grams are invented, the percentage is computed from them."""

from _t1 import page
from _t1_06 import ENERGY, P, RATIO, WATER, p_star, plot, words

from chb.figlib import BACK, FULL, figure

H = 3.6
WARMTH = ((0, 19), (3, 17.8), (6, 17), (8, 17.8), (11, 21), (14, 23), (17, 21.8), (18, 21.6), (19, 22), (20, 19), (21.5, 20.5), (24, 19.5))
GRAMS = ((0, 7.0), (17.6, 7.0), (18.3, 9.2), (19, 11.1), (20, 5.0), (24, 5.0))


def between(table, h):
    for (a, u), (b, v) in zip(table, table[1:]):
        if a <= h <= b:
            return u + (v - u) * (h - a) / (b - a)
    raise ValueError(h)


def percent(h):
    w = between(GRAMS, h) / 1000
    return 100 * P * w / (RATIO + w) / p_star(between(WARMTH, h))


assert [round(percent(h)) for h in (6, 14, 19, 20)] == [58, 40, 67, 37]


@figure("t1-06-day-in-a-room", size=(FULL, H), kind="graph",
        alt="Three graphs over the 24 hours of one day. The temperature falls to 17 degrees Celsius at 6 o'clock, rises to 23 at 14 o'clock and drops to 19 at 20 o'clock. The water stays at 7 grams for each kilogram of dry air until the evening, climbs to 11 while somebody cooks, and drops to 5 when the window opens. The relative humidity climbs to 58 percent in the night, falls to 40 in the afternoon, climbs to 67 during the cooking and drops to 37.")
def way(c):
    page(c, FULL, H)
    hours = [k / 10 for k in range(241)]
    rows = ((6.65, (14, 26), (15, 20, 25), "°C", ENERGY, lambda h: between(WARMTH, h)),
            (4.05, (0, 13), (0, 5, 10), "g/kg", WATER, lambda h: between(GRAMS, h)),
            (1.35, (20, 80), (20, 50, 80), "\\%", "#6D28D9", percent))
    for a, b, colour in ((17.6, 19, "#FDF0E1"), (19, 20, "#E3EEF7")):
        x = lambda h: 2.2 + 10.6 * h / 24
        c.path([(x(a), 1.35), (x(b), 1.35), (x(b), 8.5), (x(a), 8.5)], closed=True, color=None, fill=colour, layer=BACK)
    for k, (y, ys, ticks, unit, colour, f) in enumerate(rows):
        at = plot(c, (2.2, y, 12.8, y + 1.75), (0, 24), ys, range(0, 25, 6), ticks, tick=str if k == 2 else lambda _: "", over=0.15)
        c.curve([at(h, f(h)) for h in hours], color=colour, width=1.8)
        words(c, 0.75, y + 0.85, unit, colour=colour)
    words(c, 7.5, 0.55, "hour of the day", colour="mutedtext")
    words(c, 9.75, 8.75, "somebody cooks", pos="left")
    words(c, 11.1, 8.75, "the window opens", pos="center")
