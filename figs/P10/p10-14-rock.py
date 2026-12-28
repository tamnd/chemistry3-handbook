"""P10, Chapter 14: the rock that remembers, the curve that turned, the mud of a lake, and the summary."""

# names
from _p10_fal import (
    CAESIUM, FILL, FULL, GREY, IODINE, LINE, MAIN, MARK, NEW, SOIL, STRONTIUM, STRUT, TESTS, WRONG, block, dot, figure, grid, math, page, panel, plot, rect, ring, says, table, tint, words,
)
# end

MASS = ("142", "143", "144", "145", "146", "148", "150")
NATURE = (27.11, 12.17, 23.85, 8.30, 17.22, 5.73, 5.62)            # percent
SPLITS = (0, 28.8, 26.5, 18.9, 14.4, 8.26, 3.12)
OKLO = (1.38, 22.1, 32.0, 17.7, 15.6, 8.01, 3.40)
BLUE, ORANGE, ROCK = "#475569", "#C2410C", "#15803D"


@figure("p10-14-fingerprint-of-splits", size=(FULL, 2.9), kind="graph",
        alt="Seven groups of three columns, one group for each isotope of neodymium. For 142: nature 27, splits 0, Oklo 1.4 percent. For 143: 12, 29, 22. For 144: 24, 27, 32. For 145: 8, 19, 18. For 146: 17, 14, 16. For 148: 6, 8, 8. For 150: 6, 3, 3.")
def neodymium(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.4, 1.3, 13.2, 5.7), (0, 7), (0, 35), [], (0, 10, 20, 30), ylabel="percent of the neodymium", grid=True)
    for k, m in enumerate(MASS):
        for j, (row, colour) in enumerate(((NATURE, BLUE), (SPLITS, ORANGE), (OKLO, ROCK))):
            a = k + 0.14 + 0.25 * j
            if row[k]:
                block(c, at, a, a + 0.22, row[k], colour, 0.45, 1.0)
            else:
                words(c, at(a + 0.11, 0)[0], at(0, 1.8)[1], "0", colour=colour)
        words(c, at(k + 0.5, 0)[0], 0.95, m)
    words(c, 7.3, 0.4, "mass number of the isotope", colour="mutedtext")
    for x, colour, t in ((5.6, BLUE, "nature"), (8.2, ORANGE, "from splits"), (11.2, ROCK, "Oklo")):
        rect(c, x, 6.35, x + 0.4, 6.7, colour=colour, width=1.0, fill=tint(colour, 0.45), layer=FILL)
        words(c, x + 0.55, 6.52, t, pos="right")
    says(c, 13.4, 0.15, "measured")


@figure("p10-14-stayed-or-moved", size=(FULL, 2.6), kind="drawing",
        alt="A table. Uranium and most rare earths: hardly moved. Most pieces that are not volatile: some centimetres. Xenon: a part is still shut in in minerals. Caesium, strontium, barium: our sources say nothing.")
def stayed(c):
    page(c, FULL, 2.6)
    grid(c, 1.0, 5.9, (6.0, 5.7), (("element", "in two billion years"), ("uranium, most of the rare earths", "hardly moved"), ("most pieces that are not volatile", "moved by centimetres"), ("xenon, a noble gas", "a part is still shut in"),
                                   ("caesium, strontium, barium", "our sources say nothing")), height=0.95, fills={(4, 1): tint(GREY, 0.85)}, left=(0, 1))
    says(c, 13.4, 0.35, "not measured by us: from the sources")


AIR = [(float(r["year"]), float(r["delta14C_permil"])) for r in table("north.csv", "bomb-carbon")]
assert max(AIR, key=lambda v: v[1])[0] == 1964.5 and AIR[0][0] == 1950.5 and AIR[-1][0] == 2015.5


@figure("p10-14-curve-that-turned-in-1963", size=(FULL, 2.9), kind="graph",
        alt="Points for each year from 1950 to 2015. The difference of carbon-14 is near zero until 1955, climbs to 836 parts per thousand in 1964 and falls after that, to 265 in 1980 and near 20 in 2015. A line at August 1963 marks the treaty.")
def carbon(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.6, 1.3, 12.8, 6.1), (1948, 2018), (-50, 900), range(1950, 2016, 10), (0, 200, 400, 600, 800), "", "carbon-14 in the air of the north: difference in parts per thousand", grid=True)
    x = at(1963.6, 0)[0]
    c.segment((x, 1.3), (x, 6.1), color=NEW, width=1.4, dash="dashed")
    words(c, x - 0.15, 5.6, ["treaty of", "5 August 1963"], pos="left", colour=NEW)
    c.path([at(*v) for v in AIR], color=TESTS, width=1.0, layer=MAIN)
    for v in AIR:
        dot(c, *at(*v), TESTS, 0.06)
    for y, w in ((1964.5, "1964: 836"), (1980.5, "1980: 265")):
        v = dict(AIR)[y]
        assert round(v) == int(w[-3:]) or abs(v - int(w[-3:])) < 0.6
        p = at(y, v)
        words(c, p[0] + 0.2, p[1] + 0.15, w, pos="right")
    says(c, 13.4, 0.3, "measured")


def mud(d):
    return 6 + 88 * math.exp(-((d - 12) / 1.5) ** 2 / 2) + 60 * math.exp(-((d - 21) / 1.7) ** 2 / 2) if d < 27 else (3 if d < 28 else 0)


@figure("p10-14-problem-lake-mud", size=(FULL, 3.1), kind="graph",
        alt="Flat bars of caesium-137 for each centimetre of mud, from 0 at the top to 32 centimetres. There is a high peak at 12 centimetres and a lower one at 21 centimetres. Between them the bars are low but not zero. A grey layer of ash lies at 30 centimetres.")
def lake(c):
    page(c, FULL, 3.1)
    x0, y1, step = 2.0, 6.8, 5.3 / 33

    def y(d):
        return y1 - step * d
    rect(c, x0, y(30.5), 10.2, y(29.5), colour=None, width=0, fill=tint(LINE, 0.5), layer=FILL)
    words(c, 10.35, y(30), "ash", pos="right")
    for d in range(33):
        if mud(d):
            rect(c, x0, y(d + 0.42), x0 + 0.08 * mud(d), y(d - 0.42), colour=CAESIUM, width=0.6, fill=tint(CAESIUM, 0.5), layer=MAIN)
    c.path([(x0, y(-0.7)), (x0, y(33))], width=1.0)
    c.path([(x0, y(33)), (10.5, y(33))], arrow="->", width=1.0)
    for d in range(0, 31, 5):
        c.segment((x0 - 0.1, y(d)), (x0, y(d)), width=0.8)
        words(c, x0 - 0.15, y(d), str(d), pos="left")
    for d in (12, 21):
        v = x0 + 0.08 * mud(d)
        c.segment((v + 0.1, y(d)), (v + 0.7, y(d)), color=LINE, width=0.9)
        words(c, v + 0.8, y(d), f"depth {d} cm", pos="right")
    words(c, 0.75, (y(0) + y(30)) / 2, ["depth", "in cm"], colour="mutedtext")
    words(c, 6.2, 0.95, "caesium-137 in one kilogram of mud", colour="mutedtext")
    says(c, 13.4, 0.3, "invented")


@figure("p10-14-summary-element-road-time", size=(FULL, 3.0), kind="drawing",
        alt="A table with three columns. Iodine-131: partner chlorine, road grass, milk, thyroid, half-life 8 days, counted by its gamma line, only in the first weeks. Caesium-137: partner potassium, road clay, plant, muscle, 30 years, gamma line at 662. Strontium-90: partner calcium, road soil, milk, bone, 29 years, no gamma line, chemistry first.")
def summary(c):
    page(c, FULL, 3.0)
    rows = (("", "iodine-131", "caesium-137", "strontium-90"), ("goes with", "chlorine", "potassium", "calcium"), ("road", ["grass, milk,", "thyroid"], ["clay or plant,", "muscle"], ["soil, milk,", "bone"]), ("half-life", "8 days", "30 years", "29 years"),
            ("counted", ["gamma line, only", "in the first weeks"], ["gamma line", "at 662 keV"], ["no gamma line:", "chemistry first"]))
    fills = {(i, j): tint(colour, 0.9) for i in range(1, 5) for j, colour in ((1, IODINE), (2, CAESIUM), (3, STRONTIUM))}
    grid(c, 0.4, 7.1, (2.3, 3.5, 3.5, 3.6), rows, height=(0.85, 0.95, 1.3, 0.95, 1.3), fills=fills)
    says(c, 13.4, 0.45, "our table")
