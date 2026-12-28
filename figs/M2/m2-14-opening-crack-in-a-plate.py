"""M2, Chapter 14, fig:flp-opening. A plate with a crack from edge to edge, and the way down from the fire with one marked place."""

from _m2_14 import BAD, CLAY, FULL, HOT, arrow, crack, figure, math, page, pl, say, tint


@figure("m2-14-opening-crack-in-a-plate", size=(FULL, 2.5), kind="drawing",
        alt="At the left a clay plate with a jagged crack from one edge to the other. At the right a curve of the temperature in the kiln that falls with time, and one marked place on the way "
            "down with the word ping.")
def plate(c):
    page(c, FULL, 2.5)

    def ring(rx, ry, x=3.3, y=3.3, n=80):
        return [(x + rx * math.cos(2 * math.pi * i / n), y + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]

    c.polygon(ring(2.9, 1.75, y=3.05), color="ink", width=0.9, fill=tint(CLAY, 0.1))
    c.polygon(ring(2.9, 1.75), color="ink", width=0.9, fill=tint(CLAY, 0.4))
    c.polygon(ring(1.95, 1.08, y=3.22), color="ink", width=0.6, fill=tint(CLAY, 0.55))
    way = [(0.86, 4.25), (1.4, 3.86), (1.72, 3.9), (2.25, 3.42), (2.7, 3.5), (3.3, 3.05), (3.85, 3.12), (4.35, 2.66), (4.8, 2.72), (5.35, 2.04)]
    crack(c, way, wide=0.07)
    say(c, 3.3, 5.75, "the plate")
    say(c, 3.3, 0.7, "one crack, from edge to edge")
    f = pl.Frame(c, (0, 10), (0, 1.1), box=(8.0, 1.3, 12.6, 5.3))
    c.path([f(0, 0), f(10.4, 0)], color="ink", width=0.9, arrow="->")
    c.path([f(0, 0), f(0, 1.13)], color="ink", width=0.9, arrow="->")

    def heat(t):
        return 0.08 + 0.92 / (1 + math.exp((t - 4.2) / 1.35))

    c.path([f(i / 10, heat(i / 10)) for i in range(101)], color=HOT, width=2.2)
    t = 4.9
    c.point(f(t, heat(t)), color=BAD, r=4)
    arrow(c, f(t + 1.9, heat(t) + 0.29), f(t + 0.25, heat(t) + 0.05), ink=BAD)
    say(c, f(t + 2.0, 0)[0], f(0, heat(t) + 0.36)[1], r"\textit{ping}", color=BAD)
    say(c, 10.3, 5.75, "the way down from the fire")
    say(c, 10.3, 0.7, "time")
    say(c, 7.85, 3.55, "heat", "in the", "kiln", pos="left")
