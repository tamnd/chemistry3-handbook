"""T1, Chapter 9, a problem. The wet fibre of the mill, the boiler that burns it, and the pans that need its steam. The amounts are those of Chapter 1."""

from _t1_09 import ENERGY, FIBRE, FULL, METAL, SMOKE, SUGAR, WATER, Bands, arrow, boiler, figure, page, rect, steam, tint, words

H = 2.7


@figure("t1-09-fibre-heats-the-mill", size=(FULL, H), kind="drawing",
        alt="A band of 100 tonnes of cane goes into the mill. A band of 29 tonnes of wet fibre comes out and splits its colour: 14 tonnes of water, 14 of fibre and 1 of sugar. It goes into a boiler. A wavy red arrow says that 70 percent of the heat goes into steam, and the steam goes to the pans, which drive off 65 tonnes of water from the juice.")
def way(c):
    page(c, FULL, H)
    s = Bands(c, per_cm=42.0)
    s.band((0.2, 4.3), (2.0, 4.3), 100, FIBRE)
    words(c, 1.1, 4.3, ["cane", "100 t"])
    rect(c, 2.0, 2.9, 3.7, 5.7, width=1.3, fill=tint(METAL, 0.7))
    words(c, 2.85, 4.3, "mill")
    arrow(c, [(3.7, 5.2), (5.6, 5.2)], "mass", SUGAR)
    words(c, 4.1, 5.5, "juice, to the pans", pos="right", colour=SUGAR)
    low = Bands(c, per_cm=20.0)
    parts = (("14 t of water", 14, WATER), ("14 t of fibre", 14, FIBRE), ("1 t of sugar", 1, SUGAR))
    for (name, t, colour), y in zip(parts, low.split(3.75, [q[1] for q in parts])):
        low.band((3.7, y), (7.3, y), t, colour)
        if t > 1:
            words(c, 5.5, y, name)
    words(c, 5.5, 2.7, "1 t of sugar", colour=SUGAR)
    boiler(c, 7.3, 2.2, 2.0, 3.1)
    words(c, 8.3, 1.8, "boiler")
    arrow(c, [(8.3, 5.35), (8.3, 6.4)], "gone")
    words(c, 8.55, 6.1, "smoke", pos="right", colour=SMOKE)
    arrow(c, [(9.35, 3.75), (11.0, 3.75)], "energy", width=2.2)
    words(c, 10.2, 4.4, ["70 percent:", "steam"], colour=ENERGY)
    rect(c, 11.1, 2.9, 13.2, 4.6, width=1.3, fill=tint(SUGAR, 0.8))
    words(c, 12.15, 3.75, "pans")
    steam(c, 12.15, 4.75, 0.9)
    words(c, 12.1, 6.0, "65 t of water", colour=WATER)
    words(c, 6.7, 0.6, "Is the heat of the fibre enough for the pans?", colour="mutedtext")
