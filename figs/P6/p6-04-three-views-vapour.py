"""P6, Chapter 4, fig:mon-three-views. A cold thermometer, the atoms over its metal, and two sums for one entropy."""

from _p6_04 import (ENERGY, FULL, GREY, SMALL, STORE, WAY, arrow, disc, page, rect, tint, words)

from chb.figlib import figure


@figure("p6-04-three-views-vapour", size=(FULL, 2.8), kind="drawing",
        alt="Three views. What you see: a thermometer with a scale from minus 40 to 20 degrees Celsius, whose silver "
            "column ends at minus 39. What the atoms do: a dense layer of atoms with two single atoms far above it. "
            "What you compute: two arrows for the entropy of the metal, a short one up from zero and a long one down "
            "from the vapour, which end at the same line.")
def f(c):
    page(c, FULL, 2.8)
    for x, a, b in ((2.0, "what you see", "a cold thermometer"), (6.46, "what the atoms do", "a vapour over a metal"),
                    (11.1, "what you compute", "one entropy, two sums")):
        words(c, x, 6.75, a)
        words(c, x, 6.32, b, size=SMALL, color=GREY)
    for x in (4.2, 8.72):
        c.segment((x, 0.3), (x, 6.9), color=GREY, width=0.5)
    # the thermometer: 20 degrees are 1.3 cm
    def at(t):
        return 1.65 + 1.3 * (t + 40) / 20
    c.path([(1.75, 1.2), (1.75, 6.0), (2.25, 6.0), (2.25, 1.2)], width=1.1)
    c.circle((2.0, 0.85), 0.42, width=1.1, fill=tint(STORE, 0.45))
    rect(c, 1.9, 1.15, 2.1, at(-39), color=STORE, fill=STORE, k=0.45, width=0.5)
    for t in (-40, -20, 0, 20):
        c.segment((2.25, at(t)), (2.5, at(t)), width=0.8)
        words(c, 2.6, at(t), f"{t}".replace("-", "−"), pos="right", size=SMALL)
    words(c, 3.55, 5.55, "°C", size=SMALL)
    arrow(c, (1.0, at(-39)), (1.7, at(-39)), color=ENERGY)
    words(c, 0.95, at(-39), "−39", pos="left", color=ENERGY, size=SMALL)
    # the atoms
    for row in range(5):
        for i in range(12):
            disc(c, 4.6 + 0.335 * i + 0.16 * (row % 2), 0.55 + 0.29 * row, r=0.145, color=STORE)
    for p, q in (((5.6, 3.5), (6.15, 4.0)), ((7.7, 5.0), (7.2, 4.65))):
        disc(c, *p, r=0.145, color=WAY)
        arrow(c, (p[0] + 0.25 * (q[0] - p[0]), p[1] + 0.25 * (q[1] - p[1])), q, color=WAY)
    words(c, 6.46, 2.75, "far too thin to see", size=SMALL, color=GREY)
    # the two sums
    y0, liquid, gas = 0.75, 2.25, 5.75
    for y, s in ((y0, "zero"), (liquid, "liquid"), (gas, "vapour")):
        c.segment((10.1, y), (13.2, y), width=0.9, color="ink" if s != "liquid" else ENERGY)
        words(c, 10.0, y, s, pos="left", size=SMALL, color="ink" if s != "liquid" else ENERGY)
    arrow(c, (10.7, y0), (10.7, liquid - 0.03), color=STORE, width=2.2)
    arrow(c, (12.2, gas), (12.2, liquid + 0.03), color=WAY, width=2.2)
    words(c, 11.5, 1.45, "heats", size=SMALL, color=STORE)
    words(c, 12.05, 4.6, "mass of", size=SMALL, color=WAY, pos="left")
    words(c, 12.05, 4.2, "an atom", size=SMALL, color=WAY, pos="left")
    words(c, 12.05, 3.35, "then heats", size=SMALL, color=STORE, pos="left")
