"""S15, Chapter 3, fig:tbl-ten-substances. One mole of ten substances as cubes without gaps, drawn to one scale."""

from _s15 import STRUT, page
from _s15_03 import LOOK, TEN, cube, edge

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
K, SLANT = 0.42, 0.32
assert [round(m / d, 1) for m, d in TEN.values()] == [18.1, 27.1, 38.0, 36.9, 216.6, 15.5, 10.0, 7.1, 7.1, 10.2]


@figure("s15-03-ten-substances", size=(FULL, 3.2), kind="drawing",
        alt="Ten cubes drawn to one scale, each with its name and the mass of one mole. Upper row: water 18.02 g, salt 58.44 g, baking soda 84.01 g, chalk 100.1 g, sugar 342.3 g, which is by far the largest. Lower row: sulfur 32.06 g, aluminium 26.98 g, iron 55.85 g, copper 63.55 g, gold 197.0 g.")
def f(c):
    page(c, FULL, 3.2)
    for y, names in ((3.75, list(TEN)[:5]), (0.95, list(TEN)[5:])):
        x = 0.25
        gap = 0.6 if y > 3 else 1.0
        for name in names:
            a = K * edge(name)
            wide = max((1 + SLANT) * a, 1.5)
            cube(c, x + (wide - (1 + SLANT) * a) / 2, y, a, LOOK[name], k=SLANT)
            m = TEN[name][0]
            c.text((x + wide / 2, y - 0.28), STRUT + name)
            c.text((x + wide / 2, y - 0.68), STRUT + (f"{m:.1f} g" if m >= 100 else f"{m:.2f} g"))
            x += wide + gap
    c.segment((0.2, 3.75), (13.2, 3.75), color="muted", width=0.5)
    c.segment((0.2, 0.95), (13.2, 0.95), color="muted", width=0.5)
    c.segment((0.3, 7.5), (0.3 + 5 * K, 7.5), width=2.2)
    c.text((0.45 + 5 * K, 7.5), "5 cm", pos="right")
    c.text((4.2, 7.5), "one mole of each", pos="right", color="mutedtext")
