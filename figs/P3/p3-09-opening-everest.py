"""P3, Chapter 9, fig:ice-opening. A pot on a small stove in the snow, with the highest mountains behind."""

from _p3_09 import HEAT, STEEL, bubble, flame, page, pot, rect, thermo, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-09-opening-everest", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Snow in front, high peaks behind under a pale sky. A pot of water boils on a small gas stove. A thermometer in it shows 71 degrees Celsius. Beside it a barometer shows 253 torr.")
def opening(c):
    page(c, FULL, 3.3)
    rect(c, 0, 0, 13.46, 8.38, "#DDEAF6", None)
    c.path([(0, 5.0), (1.2, 5.9), (2.2, 5.3), (3.6, 6.7), (4.7, 5.7), (5.8, 6.3), (7.2, 5.2), (8.0, 5.6), (13.46, 4.6), (13.46, 0), (0, 0)], closed=True, fill="#B9CBDD", color=None)
    c.path([(5.6, 3.6), (7.4, 5.2), (8.3, 5.7), (9.4, 7.5), (10.0, 7.95), (10.6, 7.3), (11.6, 6.0), (12.4, 5.7), (13.46, 4.7), (13.46, 0), (5.6, 0)], closed=True, fill="#7F93AA", color="#5C7088", width=0.8)
    c.path([(9.4, 7.5), (10.0, 7.95), (10.6, 7.3), (11.6, 6.0), (10.9, 6.3), (10.5, 5.6), (10.2, 6.5), (9.8, 6.0), (9.5, 6.7), (9.0, 6.2), (8.3, 5.7)], closed=True, fill="white", color=None)
    c.path([(0, 3.4), (2.4, 3.0), (5.0, 3.5), (8.0, 2.9), (11.0, 3.4), (13.46, 3.0), (13.46, 0), (0, 0)], closed=True, fill="white", color="#9FB3C8", width=0.8)
    x = 4.6
    rect(c, x - 0.45, 0.7, x + 0.45, 1.35, "#D97706", "ink", 0.9)
    for d in (-1, 1):
        c.path([(x + 0.4 * d, 0.75), (x + 1.1 * d, 0.5)], color="ink", width=2.0)
        c.path([(x + 0.45 * d, 1.3), (x + 1.0 * d, 1.75), (x + 1.0 * d, 2.1)], color="ink", width=1.6)
    for d in (-0.45, 0, 0.45):
        flame(c, x + d, 1.4, 0.6, "#3B82F6", "#BFDBFE")
    pot(c, x, 2.12, 3.0, 2.0, 0.72)
    for u, v, r in ((-1.1, 2.4, 0.1), (-0.6, 2.9, 0.15), (-0.2, 2.45, 0.1), (0.1, 3.15, 0.18), (1.1, 2.45, 0.1), (1.05, 3.2, 0.16), (-1.05, 3.3, 0.15), (0.45, 2.35, 0.08)):
        bubble(c, x + u, v, r)
    for d in (-0.7, 0.1):
        c.path([(x + d, 4.35), (x + d + 0.25, 4.7), (x + d - 0.05, 5.05), (x + d + 0.25, 5.45)], color="#8FA3B8", width=1.4, smooth=True)
    thermo(c, x + 0.75, 2.75, 5.6, 0.55)
    words(c, x + 1.0, 5.3, "71 °C", HEAT, pos="right", size="normalsize")
    c.circle((9.3, 1.9), 1.12, n=60, fill="white", color="ink", width=1.6)
    c.circle((9.3, 1.9), 1.0, n=60, fill=None, color=STEEL, width=0.8)
    for k in range(9):
        import math
        a = math.radians(225 - 33.75 * k)
        c.segment((9.3 + 0.78 * math.cos(a), 1.9 + 0.78 * math.sin(a)), (9.3 + 0.95 * math.cos(a), 1.9 + 0.95 * math.sin(a)), color="ink", width=0.9)
    a = math.radians(225 - 270 * 253 / 800)
    c.segment((9.3, 1.9), (9.3 + 0.72 * math.cos(a), 1.9 + 0.72 * math.sin(a)), color=HEAT, width=1.6)
    c.circle((9.3, 1.9), 0.07, n=16, fill="ink", color=None)
    words(c, 9.3, 1.33, "253 torr", size="footnotesize")
    words(c, 10.75, 1.9, "barometer", pos="right")
    assert tint
