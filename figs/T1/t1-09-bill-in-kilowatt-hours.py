"""T1, Chapter 9, Section 2. From cubic metres to kilowatt hours, with either of two factors."""

from _t1_09 import FULL, GREY, METAL, SMOKE, WATER, figure, page, rect, tint, words

H = 2.3


@figure("t1-09-bill-in-kilowatt-hours", size=(FULL, H), kind="drawing",
        alt="A gas meter that has counted 222 cubic metres. Two arrows lead from it. The upper one is multiplied by 9.4, the factor of the lower heating value, and gives 2087 kilowatt hours. The lower one is multiplied by 10.5, the factor of the higher heating value, and gives 2331 kilowatt hours. It is the same gas.")
def way(c):
    page(c, FULL, H)
    c.rounded_rect(0.4, 1.7, 3.7, 4.3, 0.2, width=1.3, fill=tint(METAL, 0.55))
    rect(c, 0.75, 2.8, 3.35, 3.6, width=1.0, fill="white")
    for k, d in enumerate("00222"):
        words(c, 1.05 + 0.5 * k, 3.2, d, size="large")
        if k:
            c.segment((0.8 + 0.5 * k, 2.8), (0.8 + 0.5 * k, 3.6), color=GREY, width=0.6)
    words(c, 2.05, 2.2, "m³ of gas")
    words(c, 2.05, 4.75, "the meter", colour=GREY)
    for y, f, name, out, colour in ((4.4, "× 9.4 kWh/m³", "water as a vapour, lower value", "2087 kWh", SMOKE), (1.6, "× 10.5 kWh/m³", "water as a liquid, higher value", "2331 kWh", WATER)):
        c.rounded_rect(5.2, y - 0.6, 10.1, y + 0.6, 0.12, color=colour, width=1.0, fill=tint(colour, 0.88))
        words(c, 7.65, y + 0.22, f, colour=colour)
        words(c, 7.65, y - 0.22, name)
        c.arrow((3.85, 3.0 + 0.25 * (1 if y > 3 else -1)), (5.05, y), width=1.2)
        c.arrow((10.2, y), (10.95, y), width=1.2)
        words(c, 12.15, y, out, size="large", colour=colour)
    words(c, 12.15, 3.0, ["the same gas,", "the same heat"], colour=GREY)
