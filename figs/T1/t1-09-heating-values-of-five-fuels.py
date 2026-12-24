"""T1, Chapter 9, Section 2. The lower and the higher heating value of five fuels, for one kilogram."""

from _t1_09 import BACK, ENERGY, FULL, LOW, WATER_HEAT, figure, page, rect, scale, tint, words

H = 2.8


@figure("t1-09-heating-values-of-five-fuels", size=(FULL, H), kind="graph",
        alt="Bars for the heat of one kilogram of five fuels in megajoules, the lower heating value and the higher one: hydrogen 120.0 and 141.8, methane 50.0 and 55.5, propane 46.3 and 50.3, ethanol 26.8 and 29.7, dry wood 17.4 and 18.7. The step between them is a pale part at the end of each bar.")
def way(c):
    page(c, FULL, H)
    fuels = (("hydrogen", 120.0, 141.8), ("methane", 50.0, 55.5), ("propane", 46.3, 50.3), ("ethanol", 26.8, 29.7), ("dry wood", 17.4, 18.7))
    for name, m, heat, water in (("methane", 16.043, LOW, 2), ("hydrogen", 2.016, 241.83, 1)):
        row = next(f for f in fuels if f[0] == name)
        assert [round(heat / m, 1), round((heat + water * WATER_HEAT) / m, 1)] == [row[1], row[2]]
    x = scale(1.9, 11.2, 0, 142)
    for v in (0, 20, 40, 60, 80, 100, 120, 140):
        c.segment((x(v), 1.0), (x(v), 6.4), color="light", width=0.6, layer=BACK)
        words(c, x(v), 0.72, str(v))
    words(c, 6.6, 0.25, "heat of one kilogram, MJ", colour="mutedtext")
    for k, (name, low, high) in enumerate(fuels):
        y = 5.85 - 1.05 * k
        rect(c, x(0), y - 0.32, x(low), y + 0.32, colour=ENERGY, width=0.8, fill=tint(ENERGY, 0.4))
        rect(c, x(low), y - 0.32, x(high), y + 0.32, colour=ENERGY, width=0.8, fill=tint(ENERGY, 0.85))
        words(c, x(0) - 0.12, y, name, pos="left")
        words(c, x(high) + 0.1, y, f"{low:.1f} and {high:.1f}", pos="right")
    words(c, 8.0, 4.35, "full: the lower value", pos="right", colour=ENERGY)
    words(c, 8.0, 3.9, "pale: what the water adds", pos="right", colour=ENERGY)
