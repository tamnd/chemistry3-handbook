"""T1, Chapter 10, Section 4. The kettle on its straight line, and the pot on a weak plate, open and with a lid."""

from _t1_10 import ENERGY, FULL, GREY, IN, OUT, curve, dot, figure, math, page, plot, poly, words

H = 3.55
SECONDS = 1.5 * 4.19 * 85 / 2.2
BOILS = 35 * math.log(100 / 20)               # minutes until the pot with the lid is at 100 degrees: 120 - 100 exp(-t/35)
assert round(SECONDS) == 243 and round(BOILS) == 56


@figure("t1-10-kettle-in-time", size=(FULL, H), kind="graph",
        alt="Two graphs of temperature in degrees Celsius against time, each with a dashed line at 100. Above: the kettle climbs on a straight line from 15 degrees to 100 in 243 seconds. Below: the open pot bends over and stops at 70 degrees. The pot with the lid aims at 120 degrees, reaches 100 after 56 minutes and boils from there on.")
def way(c):
    page(c, FULL, H)
    up = plot(c, (1.4, 5.55, 10.4, 7.95), (0, 300), (0, 115), range(0, 301, 60), (0, 50, 100), "Time, s", "Kettle, °C")
    low = plot(c, (1.4, 1.05, 10.4, 3.85), (0, 90), (0, 125), range(0, 91, 15), (20, 70, 100), "Time, min", "Pot, °C")
    for at, u in ((up, 300), (low, 90)):
        c.segment(at(0, 100), at(u, 100), color=GREY, width=1.0, dash="dashed")
        words(c, 10.8, at(0, 100)[1], "it boils", pos="right", colour=GREY)
    poly(c, up, [(0, 15), (SECONDS, 100)], ENERGY)
    dot(c, up(SECONDS, 100), ENERGY)
    words(c, up(172, 0)[0], up(0, 52)[1], "1 degree in 3 seconds", pos="right", colour=ENERGY)
    curve(c, low, lambda t: 20 + 50 * (1 - math.exp(-t / 17.5)), 0, 90, OUT)
    curve(c, low, lambda t: 120 - 100 * math.exp(-t / 35), 0, BOILS, ENERGY)
    poly(c, low, [(BOILS, 100), (90, 100)], ENERGY)
    curve(c, low, lambda t: 120 - 100 * math.exp(-t / 35), BOILS, 90, ENERGY, width=1.0, dash="dotted")
    dot(c, low(BOILS, 100), ENERGY)
    words(c, 10.8, low(0, 70)[1], "open", pos="right", colour=OUT)
    words(c, low(43, 0)[0], low(0, 78)[1], "with a lid", colour=ENERGY)
    words(c, 10.8, low(0, 120)[1], "it aims here", pos="right", colour=ENERGY)
