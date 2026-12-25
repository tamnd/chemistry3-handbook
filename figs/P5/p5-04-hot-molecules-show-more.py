"""P5, Chapter 4, fig:shk-hot. The band of carbon monoxide at 298 K and at 2300 K, with the hot bands under it."""

from _p5_04 import (
    FULL,
    GREY,
    JUMP,
    SHAKE,
    TURN,
    Frame,
    across,
    figure,
    math,
    page,
    say,
    says,
)
from _p5_numbers import PAIRS, band, gauss, heat

H = 3.0
WIDE = 14.0                                  # the lines are smeared out to this full width, 1/cm
PLACES = [1900 + 2 * k for k in range(201)]


def shape(T, v):
    """The band from the rung v to the next one: its share of the molecules, minus those that the light brings down."""
    p = PAIRS["CO"]
    crowd = [math.exp(-p.step(k) / heat(T)) if k else 1.0 for k in range(12)]
    lines = band(p.step(v + 1) - (p.step(v) if v else 0), p.b(v), p.b(v + 1), T, p.d)
    whole = sum(s for *_, s in lines)
    share = (crowd[v] - crowd[v + 1]) * (v + 1) / sum(crowd)
    return [share * sum(s * gauss(x, at, WIDE) for *_, at, s in lines) / whole for x in PLACES]


@figure("p5-04-hot-molecules-show-more", size=(FULL, H), kind="spectrum",
        alt="Two spectra of carbon monoxide from 1900 to 2300 per centimetre. At 298 kelvin one band with two humps stands around 2143. At 2300 kelvin the band is wide. Under it stand three thinner bands, from rung 0, 1 and 2, each one moved a little further to the left.")
def draw(c):
    page(c, FULL, H)
    names = (("0 to 1", SHAKE, "solid"), ("1 to 2", JUMP, "dashed"), ("2 to 3", TURN, "dotted"))
    for x0, T in ((0.6, 298), (7.3, 2300)):
        f = Frame(c, (1900, 2300), (0, 1.12), (x0, 1.35, x0 + 5.8, 5.7))
        across(c, f, (1900, 2000, 2100, 2200, 2300), "wavenumber, cm⁻¹")
        parts = [shape(T, v) for v in range(8)]
        total = [sum(p) for p in zip(*parts, strict=True)]
        most = max(total)
        for (word, colour, dash), p in zip(names, parts, strict=False):
            if T > 300:
                c.polyline([f(x, y / most) for x, y in zip(PLACES, p, strict=True)], color=colour, width=1.3, dash=dash)
                y = 1.06 - 0.1 * int(word[0])
                c.segment(f(1905, y), f(1945, y), color=colour, width=1.3, dash=dash)
                say(c, *f(1953, y), word, color=colour)
        c.polyline([f(x, y / most) for x, y in zip(PLACES, total, strict=True)], color="ink", width=1.7)
        say(c, x0 + 2.9, 6.6, f"{T} K", pos="center", size="normalsize")
        say(c, x0 + 2.9, 6.15, "nearly all from the lowest rung" if T < 300 else "the thick line is the sum", pos="center", color=GREY)
    says(c, 13.3, 0.2, "calculated, each drawing with its own height")
