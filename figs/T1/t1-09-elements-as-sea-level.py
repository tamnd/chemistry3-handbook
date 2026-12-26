"""T1, Chapter 9, Section 1. Heats of formation as heights above and below the elements. Ethyne is from the table of P2, Chapter 3."""

from _t1_09 import BACK, ENERGY, FULL, GREY, WATER, figure, level, page, rect, scale, tint, words

H = 3.1


@figure("t1-09-elements-as-sea-level", size=(FULL, H), kind="energy-profile",
        alt="Heats of formation as heights in kilojoules per mole. The sea level at 0 is made of the elements: hydrogen, nitrogen, oxygen and graphite. Ethyne stands 227 above it. Below it lie ammonia at minus 46, methane at minus 75, propane at minus 105, carbon monoxide at minus 111, water vapour at minus 242, liquid water at minus 286 and carbon dioxide at minus 394.")
def way(c):
    page(c, FULL, H)
    y = scale(1.3, 6.4, -400, 250)
    rect(c, 1.35, 0.1, 13.3, y(0), colour=None, fill=tint(WATER, 0.88), layer=BACK)
    c.segment((1.35, y(0)), (13.3, y(0)), color=WATER, width=2.0)
    c.arrow((1.35, 0.1), (1.35, 7.2), width=1.0)
    words(c, 1.5, 7.2, "kJ for one mole", pos="right", colour="mutedtext")
    for v in (200, 100, 0, -100, -200, -300, -400):
        c.segment((1.27, y(v)), (1.35, y(v)), width=0.9)
        words(c, 1.25, y(v), str(v).replace("-", "−"), pos="left", gap=1.5)
    words(c, 1.6, y(0) + 0.3, "the elements: H₂, N₂, O₂, C (graphite)", pos="right", colour=WATER)
    things = (("ammonia", -45.90, "−46"), ("methane", -74.87, "−75"), ("propane", -104.7, "−105"), ("carbon monoxide", -110.53, "−111"),
              ("water vapour", -241.83, "−242"), ("liquid water{}", -285.83, "−286"), ("carbon dioxide", -393.52, "−394"),
              ("ethyne", 227, "+227"))
    for k, (name, v, t) in enumerate(things):
        x = 2.3 + 1.45 * k
        c.segment((x, y(0)), (x, y(v)), color=GREY, width=0.8, dash="dotted")
        level(c, x - 0.5, x + 0.5, y(v))
        up = v > 0
        lines = name.split(" ")
        words(c, x, y(v) + (0.3 if up else -0.3), t, colour=ENERGY if up else "ink")
        words(c, x, y(v) + (0.7 if up else -0.7 - 0.2 * (len(lines) - 1)), lines)
