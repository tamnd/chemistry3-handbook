"""T2, Chapter 3, fig:cdc-error-heat-rises. Warm air that rises over a warm plate, and an upright rod that is heated in its middle."""

from _t2_03 import BACK, FULL, GREY, HEAT, MAIN, WATER, figure, flux, math, page, rect, words


@figure("t2-03-error-heat-rises", size=(FULL, 2.9), kind="mechanism",
        alt="On the left curved arrows of warm air rise over a warm plate. On the right an upright rod that is hot in its middle, with the same wavy arrow up and down and a profile that "
            "is the same on both sides.")
def views(c):
    page(c, FULL, 2.9)
    words(c, 3.2, 6.8, "in air: the air rises")
    words(c, 10.2, 6.8, "in a solid: both ways alike")
    rect(c, 1.7, 1.2, 4.7, 1.6, colour=HEAT, fill=HEAT, k=0.4, width=1.0)
    for x, s in ((2.2, -1), (3.2, 0), (4.2, 1)):
        c.path([(x + s * 0.35 * math.sin(i / 20 * math.pi * 0.9) * i / 20 + 0.12 * math.sin(i / 20 * 5), 1.8 + 3.8 * i / 20) for i in range(21)], color=WATER, width=1.6, arrow="->",
               smooth=True)
    words(c, 3.2, 0.7, "warm plate", colour=HEAT)
    words(c, 4.9, 4.6, ["warm", "air"], pos="right", colour=WATER)
    # the rod
    x = 9.0
    n = 24
    for i in range(n):
        y = 1.0 + 5.1 * i / n
        k = abs(i + 0.5 - n / 2) / (n / 2)
        rect(c, x, y, x + 0.8, y + 5.1 / n + 0.01, colour=None, fill=HEAT, k=0.2 + 0.72 * k, width=0, layer=BACK)
    rect(c, x, 1.0, x + 0.8, 6.1, colour=GREY, width=1.1, layer=MAIN)
    words(c, x - 0.15, 3.55, ["hot", "here"], pos="left", colour=HEAT)
    flux(c, (x + 0.4, 3.85), (x + 0.4, 5.7), "heat", width=1.5)
    flux(c, (x + 0.4, 3.25), (x + 0.4, 1.4), "heat", width=1.5)
    c.segment((10.6, 1.0), (10.6, 6.1), color="ink", width=0.8)
    c.path([(10.7, 6.1), (12.4, 3.55), (10.7, 1.0)], color=HEAT, width=1.8)
    words(c, 11.5, 0.6, "temperature", colour=HEAT)
