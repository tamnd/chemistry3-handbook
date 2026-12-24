"""T1, Chapter 6, Section 4. The water in 50 m³ of air at three places, in glasses of 200 mL."""

from _t1 import page
from _t1_06 import WATER, p_star, rect, tint, words

from chb.figlib import FULL, figure

H = 2.9
PLACES = (("a bathroom after a shower", 25, 95), ("a living room", 20, 50), ("a street in winter", 0, 80))


def grams(t, percent, volume=50):
    """The mass of the water vapour in g, from pV = nRT."""
    return volume * 1000 * percent / 100 * p_star(t) * 18.015 / (8.314462618 * (t + 273.15))


assert [f"{grams(t, p) / 1000:.2f}" for _, t, p in PLACES] == ["1.09", "0.43", "0.19"]


@figure("t1-06-grams-in-a-room", size=(FULL, H), kind="graph",
        alt="Three rows of glasses of 200 millilitres. The water vapour in 50 cubic metres of a bathroom at 25 degrees Celsius and 95 percent is 1090 grams and fills five and a half glasses. A living room at 20 degrees and 50 percent has 430 grams, a little more than two glasses. A street in winter at 0 degrees and 80 percent has 190 grams, nearly one glass.")
def way(c):
    page(c, FULL, H)
    for k, (name, t, percent) in enumerate(PLACES):
        y, g = 5.05 - 2.15 * k, grams(t, percent)
        words(c, 0.2, y + 1.0, name, pos="right", gap=0)
        words(c, 0.2, y + 0.5, f"{t} °C, {percent} \\%", pos="right", gap=0, colour="mutedtext")
        left, n = g / 200, 0
        while left > 0.01:
            x, share = 5.3 + 1.05 * n, min(left, 1)
            rect(c, x + 0.05, y + 0.05, x + 0.75, y + 0.05 + 1.25 * share, colour=None, fill=tint(WATER, 0.55))
            c.path([(x, y + 1.5), (x, y), (x + 0.8, y), (x + 0.8, y + 1.5)], width=1.2)
            left, n = left - 1, n + 1
        words(c, 12.0, y + 0.7, f"{10 * round(g / 10)} g")
