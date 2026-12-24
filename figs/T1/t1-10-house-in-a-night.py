"""T1, Chapter 10, Section 4. A house with the heating off for eight hours. The area is what is saved."""

from _t1_10 import ENERGY, FULL, GREY, IN, between, curve, dot, figure, math, page, plot, poly, words

H = 3.1
LOW = 20 * math.exp(-8 / 50)
BACK_AT = 8 + 50 * math.log((40 - LOW) / 20)
assert round(LOW, 1) == 17.0 and round(BACK_AT - 8, 1) == 6.9


def inside(t):
    return 20 * math.exp(-t / 50) if t <= 8 else 40 - (40 - LOW) * math.exp(-(t - 8) / 50)


@figure("t1-10-house-in-a-night", size=(FULL, H), kind="graph",
        alt="The temperature in a house from 22 o'clock to 14 o'clock. With the heating always on it stays at 20 degrees Celsius. With the heating off it falls slowly to 17.0 degrees at 6 o'clock and then climbs back to 20 degrees at about 13 o'clock. The area between the flat line and the curve is shaded.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 10.5, 6.6), (0, 16.2), (15, 21), (0, 4, 8, 12, 16), range(15, 22), "Time of day", "Inside, °C", tick=lambda t: f"{(22 + t) % 24}:00")
    between(c, at, lambda t: 20, inside, 0, BACK_AT, ENERGY, 0.82)
    poly(c, at, [(0, 20), (16.2, 20)], GREY, dash="dashed")
    curve(c, at, inside, 0, 8, ENERGY)
    curve(c, at, inside, 8, BACK_AT, ENERGY)
    dot(c, at(8, LOW), ENERGY)
    words(c, at(3.4, 0)[0], at(0, 17.7)[1], "heating off", colour=ENERGY)
    words(c, at(12.2, 0)[0], at(0, 17.9)[1], "8 kW", pos="right", colour=ENERGY)
    words(c, at(8, 0)[0], at(0, 16.5)[1], "17.0 °C", colour=ENERGY)
    words(c, at(7.6, 0)[0], at(0, 19)[1], "degrees times hours", colour=IN)
    words(c, 10.9, at(0, 20)[1], "always on", pos="right", colour=GREY)
