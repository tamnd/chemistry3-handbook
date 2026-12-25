"""T1, Chapter 7, Section 1. Four cartridges, and the lowest temperature at which gas leaves the full one."""

from _t1 import page, tint, words
from _t1_07 import BUT, GREY, ISO, P_BUTANE, P_ISO, P_PROPANE, PROP, SEA, pure, rect

from chb.figlib import FULL, figure

H = 2.75
MOLAR = (44.096, 58.122, 58.122)                       # g/mol: propane, isobutane, butane
SHOP = (("pure butane", (0, 0, 1)), ("Campingaz CV 300", (0.20, 0, 0.80)), ("Primus Winter Gas", (0.20, 0.80, 0)), ("Optimus Energy 4-Season", (0.25, 0.70, 0.05)))


def coldest(mass):
    """The temperature at which the mixture has the pressure of the air at the sea. The shares of the mass come in."""
    n = [m / k for m, k in zip(mass, MOLAR)]
    x = [a / sum(n) for a in n]
    lo, hi = -40.0, 10.0
    for _ in range(50):
        t = (lo + hi) / 2
        p = sum(a * pure(tab, t) for a, tab in zip(x, (P_PROPANE, P_ISO, P_BUTANE)))
        lo, hi = (t, hi) if p < SEA else (lo, t)
    return (lo + hi) / 2


T = [coldest(m) for _, m in SHOP]
assert [round(t, 1) for t in T] == [-0.5, -18.2, -23.2, -25.1], T


@figure("t1-07-cartridges-of-the-shops", size=(FULL, H), kind="graph",
        alt="Four bars that show mixtures, with a temperature beside each. Butane alone: minus 0.5 degrees Celsius. Campingaz CV 300, 20 percent propane and 80 percent butane: minus 18.2. Primus Winter Gas, 20 percent propane and 80 percent isobutane: minus 23.2. Optimus Energy 4-Season, 25 percent propane, 70 percent isobutane and 5 percent butane: minus 25.1.")
def way(c):
    page(c, FULL, H)
    x0, w = 4.6, 5.8
    words(c, 0.2, 6.55, "shares of the mass, percent", pos="right", colour=GREY)
    for k, (name, colour) in enumerate((("propane", PROP), ("isobutane", ISO), ("butane", BUT))):
        rect(c, x0 + 2.15 * k, 6.4, x0 + 0.3 + 2.15 * k, 6.7, colour=colour, fill=tint(colour, 0.45), width=0.9)
        words(c, x0 + 0.4 + 2.15 * k, 6.55, name, pos="right", colour=colour)
    words(c, 12.1, 6.55, "gas down to", colour=GREY)
    for k, ((name, mass), t) in enumerate(zip(SHOP, T)):
        y = 5.0 - 1.4 * k
        words(c, x0 - 0.25, y + 0.4, name, pos="left")
        x = x0
        for m, colour in zip(mass, (PROP, ISO, BUT)):
            if m:
                rect(c, x, y, x + w * m, y + 0.8, colour=colour, fill=tint(colour, 0.45 if colour != BUT else 0.6), width=1.0)
                words(c, x + w * m / 2, y + 0.4, f"{100 * m:.0f}")
                x += w * m
        words(c, 12.1, y + 0.4, f"{t:.1f} °C".replace("-", "−"), colour="ink")
