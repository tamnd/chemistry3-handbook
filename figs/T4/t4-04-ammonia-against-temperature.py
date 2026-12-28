"""T4, Chapter 4, Section 2. Ammonia at equilibrium against the temperature for five pressures, with points of 1923. The still picture of a moving figure."""

from _t4_04 import ATM, FULL, MASS, MEASURED, curve, dot, figure, page, plot, share, words

H = 3.1
LINES = ((10, "10 atm", True), (30, "30 atm", True), (100, "100 atm", True), (200 / ATM, "200 bar", False), (300 / ATM, "300 bar", False))
INK = {"10 atm": "#1864AB", "30 atm": "#0F6868", "100 atm": "#6D28D9", "200 bar": "#8F5B00", "300 bar": "#BE123C"}


@figure("t4-04-ammonia-against-temperature", size=(FULL, H), kind="graph",
        alt="A graph of the ammonia at equilibrium in percent against the temperature from 300 to 600 degrees Celsius. Five falling curves: at 300 degrees 27 percent for 10 atmospheres and 68 for 300 bar, at 600 degrees less than 10 percent for all of them. Filled points of the table of 1923 lie on the curves for 10 and 30 atmospheres and a little above the one for 100 atmospheres.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.2, 11.0, 6.9), (300, 600), (0, 70), (300, 350, 400, 450, 500, 550, 600), (0, 10, 20, 30, 40, 50, 60, 70), "temperature, °C", "ammonia at equilibrium, percent", grid=True)
    for atm, name, old in LINES:
        ink = INK[name]
        curve(c, at, lambda t, atm=atm: share(t, atm * ATM), 300, 600, ink, width=1.7, dash="solid" if old else "dashed")
        if old:
            for (t, p), y in MEASURED.items():
                if p == atm:
                    dot(c, *at(t, y), colour=MASS)
    for k, (_, name, old) in enumerate(LINES[::-1]):
        y = 6.35 - 0.42 * k
        c.segment((8.0, y), (8.7, y), color=INK[name], width=1.7, dash="solid" if old else "dashed")
        words(c, 8.85, y, name, pos="right", colour=INK[name])
    dot(c, 8.35, 4.25, colour=MASS)
    words(c, 8.85, 4.25, "measured in 1923", pos="right")
    words(c, 13.3, 7.45, "curves: model, ideal gases", pos="left", colour="mutedtext")
