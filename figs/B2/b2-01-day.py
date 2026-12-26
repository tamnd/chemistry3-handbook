"""B2, Chapter 1: the power of a person, a day as an area, a day in four units, and why the heat has to leave."""

from _b2_01 import FAT, FULL, GREY, HEAT, INK, PROTEIN, SUGAR, Plot, card, figure, model, near, page, rect, tint, words

DAY = ((0, 8, 80, "asleep"), (8, 21, 110, "awake"), (21, 24, 236, "moving"))      # invented


@figure("b2-01-lamp-kettle-person", size=(FULL, 2.0), kind="graph",
        alt="An axis of power in watts that goes in powers of ten from 1 to 10 000. A night light stands at 5, an old lamp at 100, a person at 116, and a kettle at 2000.")
def lamp(c):
    page(c, FULL, 2.0)
    p = Plot(c, (0.8, 2.0, 12.7, 4.6), (1, 10000), (0, 1), logx=True)
    p.axes((1, 10, 100, 1000, 10000), (), "power, W", "", left=False)
    near(10e6 / 86400, 116, 0)
    for v, said, ink in ((5, "night light, 5 W", INK), (2000, "kettle, 2000 W", INK)):
        u = p.u(v)
        c.segment((u, 2.0), (u, 2.75), color=ink, width=1.0)
        c.point((u, 2.75), color=ink, r=2.2)
        words(c, u, 3.15, said, ink)
    u = p.u(100)
    c.segment((u, 2.0), (u, 2.75), color=SUGAR, width=1.0)
    c.point((u, 2.75), color=SUGAR, r=2.2)
    words(c, u - 0.2, 2.8, "old lamp, 100 W", SUGAR, pos="left")
    w = p.u(116)
    c.segment((w, 2.0), (w, 3.75), color=HEAT, width=1.4)
    c.point((w, 3.75), color=HEAT, r=2.8)
    words(c, w, 4.2, "a person with 10 MJ in a day, 116 W", HEAT)


@figure("b2-01-walk-through-a-day", size=(FULL, 2.9), kind="graph",
        alt="A graph of power against the hours of a day. Three rectangles: 80 watts for 8 hours asleep, 110 watts for 13 hours awake, 236 watts for 3 hours moving. A dashed line shows the mean, 116 watts.")
def day(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.6, 1.3, 12.9, 6.5), (0, 24), (0, 300))
    p.axes(range(0, 25, 4), (0, 100, 200, 300), "time, h", "power, W")
    total = sum((b - a) * w for a, b, w, _ in DAY)
    near(total, 2778, 0)
    near(total / 24, 116, 0)
    near(total * 3.6 / 1000, 10.0, 1)
    for (a, b, w, said), ink in zip(DAY, (FAT, SUGAR, HEAT), strict=True):
        rect(c, p.u(a), p.v(0), p.u(b), p.v(w), tint(ink, 0.72), ink, 0.9)
        v = p.v(180 if w > 200 else w / 2)
        words(c, (p.u(a) + p.u(b)) / 2, v + 0.25, said, ink)
        words(c, (p.u(a) + p.u(b)) / 2, v - 0.25, f"{w} W", ink)
    p.level(total / 24, color=INK, width=1.1)
    p.text(0.3, total / 24 + 18, "mean 116 W", INK, pos="right")
    p.text(0.3, 278, "area: 10.0 MJ", INK, pos="right")
    model(c, p.u(24), 6.95, "an invented day")


@figure("b2-01-a-day-in-four-units", size=(FULL, 2.4), kind="drawing",
        alt="Four cards for one day. 10 megajoules in the middle on the left. Divided by the seconds of a day it is 116 watts. Divided by 460 kilojoules for a mole it is 21.7 moles of oxygen, 539 litres. Times 0.85 this is 18.5 moles of carbon dioxide, 813 grams.")
def units(c):
    page(c, FULL, 2.4)
    near(21.7 * 24.8, 538, 0)
    near(10000 / 460 * 24.79, 539, 0)
    near(0.85 * 10000 / 460 * 44.009, 813, 0)

    def one(x, y, w, big, small, ink):
        card(c, x, y, x + w, y + 1.35, ink, tint(ink, 0.92), 1.3)
        words(c, x + w / 2, y + 0.92, big, ink)
        words(c, x + w / 2, y + 0.4, small)

    one(0.15, 2.35, 2.7, "10 MJ", "energy", HEAT)
    one(5.6, 4.35, 3.0, "116 W", "power", SUGAR)
    one(5.6, 0.45, 3.0, r"21.7 mol $\mathrm{O_2}$", "539 L in", PROTEIN)
    one(10.3, 0.45, 3.0, r"18.5 mol $\mathrm{CO_2}$", "813 g out", INK)
    c.arrow((2.95, 3.3), (5.5, 4.9), color=GREY, width=1.4)
    words(c, 3.5, 4.7, "in 86 400 s", GREY)
    c.arrow((2.95, 2.75), (5.5, 1.25), color=GREY, width=1.4)
    words(c, 3.4, 1.4, "460 kJ/mol", GREY)
    c.arrow((8.7, 1.12), (10.2, 1.12), color=GREY, width=1.4)
    words(c, 9.45, 1.5, "0.85", GREY)


@figure("b2-01-heat-must-leave", size=(FULL, 2.6), kind="graph",
        alt="A graph of a computed temperature against time for a day. A straight line climbs from 37 to 78 degrees Celsius, by 1.7 degrees in each hour.")
def heat(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.5, 1.3, 12.9, 5.7), (0, 24), (30, 80))
    p.axes(range(0, 25, 4), range(30, 81, 10), "time without a way out for the heat, h", "temperature, °C", grid=True)
    rise = 10000 / (70 * 3.5)
    near(rise, 41, 0)
    near(rise / 24, 1.7, 1)
    near(37 + rise, 78, 0)
    p.points([0, 24], [37, 37 + rise], HEAT, 2.0)
    p.level(37)
    p.text(23.7, 34, "a living body stays here", GREY, pos="left")
    p.text(11.2, 63, "1.7 K in each hour, computed", HEAT, pos="left")


@figure("b2-01-summary-first-books", size=(FULL, 3.0), kind="drawing",
        alt="The books of one day. In: fuel, 448 grams, and oxygen, 696 grams. Out: carbon dioxide, 813 grams, water, about 330 grams, and heat, 10 megajoules. In the middle a box with the words: bomb or body. Below are three sums: from grams to kilojoules with 37, 17 and 17, from megajoules to watts with 86 400 seconds, from kilojoules to moles of oxygen with 460.")
def books(c):
    page(c, FULL, 3.0)
    half = 10000 / 460 / 2
    fuel = half / 6 * 180.156 + half / 23 * 256.42
    near(fuel, 448, 0)
    near(2 * half * 31.998, 696, 0)
    assert abs(fuel + 696 - 813 - 330) < 3
    words(c, 1.9, 7.1, "in", GREY)
    words(c, 11.5, 7.1, "out", GREY)

    def one(x, y, w, a, b, ink):
        card(c, x, y, x + w, y + 0.8, ink, tint(ink, 0.92), 1.2)
        words(c, x + 0.2, y + 0.4, a, ink, pos="right")
        words(c, x + w - 0.2, y + 0.4, b, pos="left")

    one(0.15, 5.65, 3.7, "fuel", "448 g", SUGAR)
    one(0.15, 4.45, 3.7, "oxygen", "696 g", PROTEIN)
    one(9.3, 5.95, 4.0, "carbon dioxide", "813 g", INK)
    one(9.3, 4.95, 4.0, "water", "about 330 g", "#1D4ED8")
    one(9.3, 3.95, 4.0, "heat", "10 MJ", HEAT)
    card(c, 5.1, 4.3, 8.05, 6.6, GREY, "white", 1.4)
    words(c, 6.58, 5.75, "bomb or body:")
    words(c, 6.58, 5.2, "the same books")
    for y in (6.05, 4.85):
        c.arrow((3.95, y), (5.0, y), color=GREY, width=1.4)
    for y in (6.35, 5.35, 4.35):
        c.arrow((8.15, y), (9.2, y), color=GREY, width=1.4)
    c.segment((0.15, 3.35), (13.3, 3.35), color="#CBD5E1", width=0.8)
    ways = (
        ("grams to kilojoules", r"37, 17 and 17 kJ/g", "a label"),
        ("megajoules to watts", "in 86 400 s", "10 MJ are 116 W"),
        ("kilojoules to oxygen", "460 kJ/mol", "10 MJ are 21.7 mol"),
    )
    for k, (a, b, d) in enumerate(ways):
        x = 2.25 + 4.45 * k
        words(c, x, 2.7, a)
        words(c, x, 1.9, b, HEAT)
        words(c, x, 1.1, d, GREY)
