"""T4, Chapter 13: two streams that cool and two that are warmed"""

from _t4_13 import arrow, ENERGY, figure, FULL, page, plot, says, WATER, words

H = 2.8


@figure("t4-13-problem-heat-pair", size=(FULL, H), kind="graph",
        alt="Four streams on a scale of temperature. G1 cools from 180 to 60 °C and gives 12 megawatts. G2 cools from 70 to 30 °C and gives 4. T1 is warmed from 15 to 50 °C and takes 3.5. T2 is warmed from 100 to 160 °C and takes 6.")
def f(c):
    page(c, FULL, H)
    f = plot(c, (1.4, 0.75, 12.9, 6.7), (0, 4), (0, 200), yticks=(0, 50, 100, 150, 200), xticks=(), ylabel="°C", xlabel="")
    for k, (name, t0, t1, mw) in enumerate((("G1", 180, 60, "12 MW"), ("G2", 70, 30, "4 MW"), ("T1", 15, 50, "3.5 MW"), ("T2", 100, 160, "6 MW"))):
        x = k + 0.45
        ink = ENERGY if k < 2 else WATER
        c.path([f(x, t0), f(x, t1)], color=ink, width=4, arrow="->")
        sign = 6 if t0 > t1 else -6
        words(c, *f(x + 0.06, t0 - sign * 0.6), f"{t0} °C", pos="right", colour=ink)
        words(c, *f(x + 0.06, t1 + sign * 0.6), f"{t1} °C", pos="right", colour=ink)
        words(c, *f(x + 0.06, (t0 + t1) / 2), f"{name}, {mw}", pos="right")
    words(c, *f(1.0, 193), "must be cooled", colour=ENERGY)
    words(c, *f(3.0, 193), "must be warmed", colour=WATER)
    says(c, 13.2, 0.2, "invented")
