"""F6, Chapter 1, fig:fcm-boils. Where copper, lead and zinc melt and boil (PubChem, elements), with a line at 1000 degrees."""

from _f6_01 import FIRE, FULL, GREY, STONE, figure, page, say, tint

METALS = (("copper", 1085, 2560), ("lead", 327, 1749), ("zinc", 420, 907))
X0, X1, TOP = 1.7, 12.9, 2800
SOLID, LIQUID, GAS = STONE, "#0F6868", "#F59F00"


@figure("f6-01-metal-that-boils", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three bars on a scale of temperature from 0 to 2800 degrees. Copper is solid to 1085 and liquid to 2560. Lead is solid to 327 and liquid to 1749. Zinc is solid to 420, liquid to 907 "
            "and then a gas. A line at 1000 degrees goes through solid copper, liquid lead and gaseous zinc.")
def boils(c):
    page(c, FULL, 2.3)
    at = lambda t: X0 + t / TOP * (X1 - X0)
    for t in range(0, 2801, 400):
        c.segment((at(t), 0.98), (at(t), 1.1), color="ink", width=0.9)
        say(c, at(t), 0.68, str(t), color=GREY)
    c.segment((X0, 1.1), (X1, 1.1), color="ink", width=0.9)
    say(c, (X0 + X1) / 2, 0.22, "temperature in °C")
    for k, (name, melts, boils_at) in enumerate(METALS):
        y = 4.35 - 1.15 * k
        say(c, X0 - 0.2, y, name, pos="left")
        for a, b, colour, words in ((0, melts, SOLID, "solid"), (melts, boils_at, LIQUID, "liquid"), (boils_at, TOP, GAS, "gas")):
            c.polygon([(at(a), y - 0.3), (at(b), y - 0.3), (at(b), y + 0.3), (at(a), y + 0.3)], color=colour, fill=tint(colour, 0.6), width=0.9)
            if b - a > 300:
                if a < 1000 < b:
                    a, b = (1000, b) if b - 1000 > 1000 - a else (a, 1000)
                say(c, at((a + b) / 2), y, words)
    c.segment((at(1000), 1.1), (at(1000), 5.15), color=FIRE, width=2.0)
    say(c, at(1000), 5.45, "1000 °C: here zinc is set free", color=FIRE)
