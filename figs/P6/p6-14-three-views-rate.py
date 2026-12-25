"""P6, Chapter 14, fig:top-three-views. A rate as a bulb, as two molecules and as a hill with a line."""

from _p6_14 import BACK, ENERGY, FULL, GREY, MANY, MARK, SMALL, WAY, arrow, ball, line, page, rect, slope, tint, two_atoms, words

from chb.figlib import figure


@figure("p6-14-three-views-rate", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. Left: a closed bulb of glass with a pale violet gas in a hot bath with a thermometer. Middle: two pairs of "
        "atoms, H and I, that fly towards each other. Right: a hill between two valleys with a red line at its top.")
def f(c):
    page(c, FULL, 2.7)
    for x, s in ((2.1, "what you see"), (6.7, "what the molecules do"), (11.3, "what you count")):
        words(c, x, 6.45, s)
    rect(c, 0.5, 1.5, 3.7, 4.0, color=None, fill=MANY, k=0.82, layer=BACK)
    c.path([(0.5, 4.5), (0.5, 1.5), (3.7, 1.5), (3.7, 4.5)], width=1.4)
    c.segment((0.5, 4.0), (3.7, 4.0), color=MANY, width=0.9)
    c.circle((1.7, 2.75), 0.82, width=1.3, fill=tint("#7C3AED", 0.80))
    c.path([(1.62, 3.55), (1.62, 5.0), (1.78, 5.0), (1.78, 3.55)], width=1.2, fill=tint("#7C3AED", 0.80))
    c.path([(3.05, 2.0), (3.05, 5.4), (3.25, 5.4), (3.25, 2.0)], closed=True, width=0.9, fill="white", layer=MARK)
    c.segment((3.15, 2.0), (3.15, 4.7), color=ENERGY, width=1.8, layer=MARK)
    c.circle((3.15, 1.98), 0.16, color=ENERGY, fill=ENERGY, layer=MARK)
    words(c, 2.1, 1.05, "a closed bulb, hot", size=SMALL)
    for x, y, a, s in ((5.55, 4.4, 35, 1), (7.8, 2.8, 200, -1)):
        two_atoms(c, x, y, "H", "I", turn=a, r=0.42)
        arrow(c, (x + s * 0.75, y - s * 0.52), (x + s * 1.25, y - s * 0.88), color=GREY, width=1.6)
    words(c, 6.7, 1.05, "two molecules meet", size=SMALL)
    up = slope(c, 9.5, 13.1, 2.0, 2.4, sharp=2.6, foot=1.5)
    line(c, (11.3, 3.9), (11.3, 5.6))
    for x, n in ((9.95, 5), (12.65, 3)):
        for i in range(n):
            ball(c, x + 0.24 * (i % 3) - 0.24, up(x) + 0.16 + 0.24 * (i // 3), 0.1)
    arrow(c, (10.85, 4.75), (11.75, 4.75), color=WAY, width=1.6)
    words(c, 11.3, 1.05, "crossings of a line", size=SMALL)
