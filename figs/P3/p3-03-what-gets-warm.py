"""P3, Chapter 3, fig:tab-who. The share of the water, the steel and the rest in the heat capacity."""

from _p3_03 import GREY, STEEL, page, rect, tint, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
C, WATER_G, BOMB_G = 14306, 3094.0, 276.4            # J/K; the water, and the bomb as grams of water
EACH = 4.181


@figure("p3-03-what-gets-warm", size=(W, 1.75), aspect="auto", kind="graph",
        alt="One long bar for 14,306 joules per kelvin: the water 12,936, the steel vessel 1156, and bucket, stirrer and the rest 214.")
def who(c):
    page(c, W, 1.75)
    water, bomb = WATER_G * EACH, BOMB_G * EACH
    rest = C - water - bomb
    assert round(water) == 12936 and round(bomb) == 1156 and round(rest) == 214
    x0, total = 0.3, 2.54 * W - 0.6
    x = x0
    for v, col in ((water, "#A9CCEB"), (bomb, STEEL), (rest, tint(GREY, 0.2))):
        rect(c, x, 1.7, x + total * v / C, 2.9, col)
        x += total * v / C
    a = x0 + total * water / C
    b = a + total * bomb / C
    words(c, x0 + total * water / C / 2, 2.3, r"water $12{,}936$ J/K, 90 \%")
    words(c, (a + b) / 2, 2.3, r"8 \%")
    c.segment(((a + b) / 2, 1.68), (a - 0.4, 1.1), color="muted", width=0.7)
    words(c, a - 0.5, 0.95, "steel vessel 1156 J/K", pos="left")
    c.segment(((b + x) / 2, 2.92), (b - 0.5, 3.6), color="muted", width=0.7)
    words(c, b - 0.6, 3.75, "bucket, stirrer, thermometer: 214 J/K", pos="left")
