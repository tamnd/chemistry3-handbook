"""F3, Chapter 13, fig:con-before-and-after-2019. Thirteen quantities: which were exact before 2019, and which are now."""

from _f3_13 import FIXED, READ, tint

from chb.figlib import FULL, figure

ROWS = [("speed of light", 1, 1), ("Planck constant", 0, 1), ("charge of the electron", 0, 1), ("Boltzmann constant", 0, 1), ("Avogadro constant", 0, 1),
        ("gas constant", 0, 1), ("Faraday constant", 0, 1), ("the cylinder of the kilogram", 1, 0), ("triple point of water", 1, 0),
        ("molar mass of carbon-12", 1, 0), ("magnetic constant", 1, 0), ("mass of the electron", 0, 0), ("constant of gravitation", 0, 0)]
assert sum(b for _, b, _ in ROWS) == 5 and sum(a for _, _, a in ROWS) == 7


@figure("f3-13-before-and-after-2019", size=(FULL, 3.42), kind="drawing",
        alt="A list of thirteen quantities with a mark for before 2019 and one for today. Exact both times: the speed of light. Exact only today: the Planck, "
            "Boltzmann, Avogadro, gas and Faraday constants and the charge of the electron. Exact only before: the cylinder of the kilogram, the triple point of "
            "water, the molar mass of carbon-12 and the magnetic constant. Measured both times: the mass of the electron and the constant of gravitation.")
def before_and_after(c):
    a, b, top = 7.6, 10.9, 8.11
    c.text((a, top), "before 2019", pos="center")
    c.text((b, top), "today", pos="center")
    for i, (name, before, after) in enumerate(ROWS):
        y = top - 0.62 - 0.56 * i - 0.18 * ((i > 0) + (i > 6) + (i > 10))
        c.text((0, y), name, pos="right", gap=0)
        if before != after:
            c.arrow((a + 1.05, y), (b - 1.05, y), color="muted", width=0.7)
        for x, exact in ((a, before), (b, after)):
            colour = FIXED if exact else READ
            c.polygon([(x - 0.95, y - 0.23), (x + 0.95, y - 0.23), (x + 0.95, y + 0.23), (x - 0.95, y + 0.23)],
                      fill=tint(colour, 0.72) if exact else "white", color=colour, width=0.8)
            c.text((x, y), "exact" if exact else "measured", pos="center", size="footnotesize")
