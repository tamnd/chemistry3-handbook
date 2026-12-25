"""B2, Chapter 7, fig:cit-check-filling. Four events at the store of helpers."""

from _b2_07 import FULL, SMALL, figure, page, road, say

H = 2.5


@figure("b2-07-check-filling", size=(FULL, H), kind="mechanism",
        alt="Four panels, each with a small ring. A: pyruvate and carbon dioxide become oxaloacetate. B: glutamate becomes 2-oxoglutarate. C: citrate goes out to the place where fat is made. D: an acetyl group comes in, and two carbon dioxide go out.")
def draw(c):
    page(c, FULL, H)
    data = (("A", r"pyruvate, $\mathrm{CO_2}$", "oxaloacetate", 1), ("B", "glutamate", "2-oxoglutarate", 1), ("C", "citrate", "to the place of fat", 0),
            ("D", "acetyl group", r"2 $\mathrm{CO_2}$", 2))
    for k, (t, first, second, way) in enumerate(data):
        x0, y0 = 6.8 * (k % 2), 3.25 * (1 - k // 2)
        c.rounded_rect(x0 + 0.1, y0 + 0.1, x0 + 6.5, y0 + 3.05, 0.12, color="#D5D9DE", width=0.8)
        say(c, x0 + 0.4, y0 + 2.7, t)
        X, Y, R = x0 + (4.9 if way == 1 else 1.7 if way == 0 else 3.3), y0 + 1.45, 0.8
        for j in range(3):
            road(c, X, Y, R, 90 - 120 * j, -15 - 120 * j, width=1.5)
        if way == 1:
            c.arrow((x0 + 2.6, Y), (X - R - 0.12, Y), width=1.6)
            say(c, x0 + 1.45, Y, first)
            say(c, X, Y, second, size=SMALL) if len(second) < 8 else say(c, X, y0 + 0.36, second, size=SMALL)
        elif way == 0:
            c.arrow((X + R + 0.12, Y), (x0 + 3.9, Y), width=1.6)
            say(c, X, Y, first, size=SMALL)
            say(c, x0 + 5.05, Y, second)
        else:
            c.arrow((x0 + 1.7, Y + 0.6), (X - 0.65, Y + 0.6), width=1.6)
            say(c, x0 + 1.05, Y + 0.15, first)
            c.arrow((X + 0.65, Y + 0.6), (x0 + 4.9, Y + 0.6), width=1.6)
            say(c, x0 + 5.5, Y + 0.6, second)
