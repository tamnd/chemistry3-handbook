"""T4, Chapter 12, Section 4. Three generations of the carbonylation. The numbers are those of the two articles."""

from _t4_12 import ENERGY, FULL, GREY, RIGHT, elements, figure, page, panel, rect, says, tint, words

H = 2.6
ROWS = (("Co", "cobalt", "1960", (600, 600), "600 bar", "230 °C", ENERGY), ("Rh", "rhodium", "1970", (30, 60), "30 to 60 atm", "150 to 200 °C", RIGHT), ("Ir", "iridium", "1990s", None, "in the vessels", "of rhodium", "#1D4ED8"))


@figure("t4-12-three-metals", size=(FULL, H), kind="graph",
        alt="Three panels. Cobalt, 1960: a tall bar for 600 bar, 230 degrees Celsius. Rhodium, 1970: a low bar for 30 to 60 atmospheres, 150 to 200 degrees. Iridium, 1990s: no bar, with the words in the vessels of rhodium, with less water.")
def way(c):
    page(c, FULL, H)
    for k, (sign, name, year, p, press, heat, ink) in enumerate(ROWS):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.1, x0 + 4.3, 5.85, None, ink)
        elements.atom(c, (x0 + 0.75, 5.0), sign, r=0.5, show="symbol")
        words(c, x0 + 1.45, 5.0, [name, year], pos="right")
        c.segment((x0 + 0.5, 1.75), (x0 + 1.9, 1.75), width=1.2)
        if p:
            low, high = (0.0042 * v * 1.0 for v in p)
            rect(c, x0 + 0.85, 1.75, x0 + 1.55, 1.75 + low, colour=ink, fill=tint(ink, 0.4))
            if high > low:
                rect(c, x0 + 0.85, 1.75 + low, x0 + 1.55, 1.75 + high, colour=ink, fill=tint(ink, 0.8))
            words(c, x0 + 1.75, 1.75 + max(high - 0.3, 0.25), press, pos="right", colour=ink)
            words(c, x0 + 2.15, 1.15, heat)
        else:
            words(c, x0 + 2.15, 2.4, [press, heat], colour=ink)
            words(c, x0 + 2.15, 1.15, "with less water")
        words(c, x0 + 2.15, 0.55, ["hard on the steel", "over 99 % into acid".replace("%", r"\%"), "with ruthenium"][k], colour="mutedtext")
    says(c, 13.3, 6.25, "claimed in the sources, bars show the pressure")
