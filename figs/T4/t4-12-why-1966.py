"""T4, Chapter 12, Section 2. Two chains of reasons, of 1923 and of 1966."""

from _t4_12 import ENERGY, FULL, RIGHT, arrow, figure, page, says, unit, words

H = 2.0


@figure("t4-12-why-1966", size=(FULL, H), kind="story",
        alt="Two rows of boxes with arrows. 1923: sulfur in the gas, so zinc and chromium oxide, so more than 300 degrees Celsius, so 250 to 350 atmospheres. 1966: hardly any sulfur, so copper and zinc oxide, so 250 degrees Celsius, so 50 to 100 atmospheres.")
def way(c):
    page(c, FULL, H)
    for y, year, ink, steps in ((3.75, "1923", ENERGY, (["sulfur", "in the gas"], ["oxides of zinc", "and chromium"], ["more than", "300 °C"], ["250 to", "350 atm"])),
                                (1.6, "1966", RIGHT, (["hardly any", "sulfur"], ["copper with", "zinc oxide"], ["250 °C", "is enough"], ["50 to 100 atm", "are enough"]))):
        words(c, 0.15, y, year, pos="right", colour=ink)
        xs = (2.4, 5.55, 8.7, 11.85)
        for x, lines in zip(xs, steps):
            unit(c, x, y, lines, w=2.45, h=1.25, colour=ink, strong=True)
        for a, b in zip(xs, xs[1:]):
            arrow(c, [(a + 1.27, y), (b - 1.27, y)], colour="ink", width=1.6)
    says(c, 13.3, 0.35, "drawn as a chain of reasons")
