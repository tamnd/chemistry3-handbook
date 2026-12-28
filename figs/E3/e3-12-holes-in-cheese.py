"""E3, Chapter 12, fig:mbc-holes. From lactate to a hole in the cheese."""

from _e3_12 import (
    ACID,
    FULL,
    INK,
    arrow,
    ball,
    figure,
    gas,
    math,
    page,
    rod,
    tint,
    words,
)


@figure("e3-12-holes-in-cheese", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Three panels from left to right. First, rods of bacteria sit among violet balls of lactate. Then the same place has "
            "other balls and small rings of gas. Last, the rings have moved to a dark speck and blown one large round hole.")
def holes_in_cheese(c):
    page(c, FULL, 2.6)
    for k, (top, says) in enumerate((("lactate is left", "first bacteria are done"), ("the second shift", "two acids and a gas"), ("a weak place", "the gas blows a bubble"))):
        a, b = 0.15 + 4.6 * k, 4.1 + 4.6 * k
        c.rounded_rect(a, 1.05, b, 5.55, 0.12, fill=tint("#F2C94C", 0.6), color=INK, width=1.0)
        words(c, (a + b) / 2, 6.0, top)
        words(c, (a + b) / 2, 0.55, says)
        if k < 2:
            arrow(c, (b + 0.08, 3.3), (b + 0.57, 3.3))
    SPOTS = ((0.6, 4.9), (1.4, 5.0), (2.3, 4.6), (3.2, 5.0), (0.8, 3.9), (1.7, 3.6), (2.8, 3.7), (3.6, 4.1), (0.6, 2.7), (1.5, 2.4), (2.4, 2.8), (3.4, 2.9), (0.9, 1.6), (2.0, 1.6), (3.1, 1.8))
    for x, y in SPOTS:
        ball(c, x, y, ACID, 0.13)
    for k, (x, y) in enumerate(SPOTS):
        if k % 4 == 3:
            gas(c, x + 4.6, y, 0.15)
        else:
            ball(c, x + 4.6, y, "#1D4ED8" if k % 4 == 2 else "#DB2777", 0.13)
    for x, y, t in ((5.55, 4.45, 20), (7.0, 4.15, -30), (6.8, 2.15, 40), (5.65, 3.25, -15), (7.65, 2.35, 80)):
        rod(c, x, y, 0.5, 0.18, t)
    c.circle((11.3, 3.3), 1.05, fill="white", color=INK, width=1.3)
    c.path([(10.45, 2.65), (10.72, 2.8)], color=INK, width=2.6)
    words(c, 11.3, 3.3, "gas")
    for x, y, a in ((9.75, 4.95, -45), (12.9, 4.9, 225), (9.7, 1.6, 45), (12.9, 1.6, 135)):
        gas(c, x, y, 0.15)
        r = math.radians(a)
        arrow(c, (x + 0.28 * math.cos(r), y + 0.28 * math.sin(r)), (x + 0.85 * math.cos(r), y + 0.85 * math.sin(r)), width=1.3)
