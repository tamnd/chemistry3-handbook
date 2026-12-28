"""T4, Chapter 12, summary. The map: all feeds go through synthesis gas, and roads lead on to the goods."""

from _t4_12 import CO2_INK, ENERGY, FULL, GREY, MASS, PETROL, RIGHT, WAX, figure, mol, page, stream, unit, words

H = 3.4


@figure("t4-12-summary-one-carbon-map", size=(FULL, H), kind="drawing",
        alt="A map with arrows from left to right. Natural gas, coal, wood and waste, and carbon dioxide with hydrogen lead to synthesis gas. From it one road goes up to methanol and one down to chains of many lengths. Methanol leads to glue, fuel, alkenes for plastics, and with carbon monoxide to acetic acid. The chains lead to petrol, diesel and wax.")
def way(c):
    page(c, FULL, H)
    gas = unit(c, 4.75, 4.1, ["synthesis gas"], w=2.4, h=1.0, colour=MASS, strong=True)
    for y, name in ((7.3, ["natural gas"]), (5.4, ["coal"]), (3.0, ["wood, waste"]), (1.0, ["carbon dioxide", "and hydrogen"])):
        b = unit(c, 1.45, y, name, w=2.6, h=1.0, colour=CO2_INK if y == 1.0 else GREY)
        stream(c, (b[0] + 1.3, y), (3.5, 4.1 + 0.13 * (y - 4.1)))
    me = unit(c, 7.9, 6.0, ["methanol"], w=2.0, h=1.0, colour="#1D4ED8", strong=True)
    mol(c, 7.95, 7.0, "CH3OH", 0.2)
    ch = unit(c, 7.9, 1.7, ["chains of", "all lengths"], w=2.0, h=1.1, colour=PETROL, strong=True)
    stream(c, (5.6, 4.6), (6.85, 5.8))
    stream(c, (5.6, 3.6), (6.85, 2.0))
    for y, name, ink in ((7.9, "glue and resins", "#B45309"), (6.65, "fuel", ENERGY), (5.4, "alkenes, plastics", "#1D4ED8"), (4.15, "acetic acid", RIGHT)):
        unit(c, 11.85, y, [name], w=2.9, h=0.85, colour=ink)
        stream(c, (8.95, 6.0 + 0.12 * (y - 6.0)), (10.35, y))
    stream(c, (5.98, 4.1), (10.35, 4.0), says_="carbon monoxide", side=-1, at=0.42)
    for y, name, ink in ((2.45, "petrol, diesel", PETROL), (0.95, "wax", WAX)):
        unit(c, 11.85, y, [name], w=2.9, h=0.85, colour=ink)
        stream(c, (8.95, 1.7 + 0.2 * (y - 1.7)), (10.35, y))
    c.path([(11.3, 1.42), (11.3, 1.98)], color=WAX, width=1.2, arrow="->")
    words(c, 11.45, 1.68, "cut", pos="right", colour=WAX)
