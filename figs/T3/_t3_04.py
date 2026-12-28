"""The numbers and the small drawings of T3, Chapter 4. Twelve liquids with their place on the map, their heat and their marks; the loop
of a solvent; the jars of the home lab. Every number of the chapter that can be computed is computed here.

    distance(LIQUIDS["ethanol"].place, SOLID)      7.5
    jar(c, 3.0, 1.0, water=0.6, sand=0.3, says="1")
"""

import math
from collections import namedtuple

from _t3 import GONE, GREY, MASS, ROUND, STRUT, WATER, tint
from _t3_03 import Paper, bar, dot
from _t3_numbers import BOIL_KG, molar

# ------------------------------------------------------------------------------------------------ twelve liquids
# place: 2021, table of larsen2021, in the root of a megapascal. bp in degrees Celsius. heat in kJ/mol at the boiling point (nistsolvents2026).
# field: 1 recommended ... 6 highly hazardous, the ranking of the survey in welton2015, 0 not in it. marks: waste, health, fire, water and air.
Liquid = namedtuple("Liquid", "place bp heat formula field marks")
LIQUIDS = {
    "water": Liquid((15.5, 16.0, 42.3), 100, 40.65, "H2O", 1, (3.7, 9.5, 8.9, 8.9)),
    "ethanol": Liquid((15.8, 8.8, 19.4), 78, 38.56, "C2H6O", 1, (4.2, 8.9, 7.7, 6.7)),
    "2-propanol": Liquid((15.8, 6.1, 16.4), 82, 39.85, "C3H8O", 1, (4.4, 7.7, 6.9, 7.5)),
    "1-butanol": Liquid((16.0, 5.7, 15.8), 118, 43.29, "C4H10O", 1, (6.4, 7.0, 8.5, 5.2)),
    "acetone": Liquid((15.5, 10.4, 7.0), 56, 29.1, "C3H6O", 2, (3.3, 7.7, 6.0, 7.7)),
    "ethyl acetate": Liquid((15.8, 5.3, 7.2), 77, 31.94, "C4H8O2", 1, (4.9, 8.4, 7.1, 6.7)),
    "butyl acetate": Liquid((15.8, 3.7, 6.3), 126, 36.28, "C6H12O2", 0, (8.0, 8.9, 8.9, 4.9)),
    "toluene": Liquid((18.0, 1.4, 2.0), 111, 33.18, "C7H8", 3, (7.4, 6.5, 7.1, 3.7)),
    "heptane": Liquid((15.3, 0.0, 0.0), 98, 31.77, "C7H16", 3, (5.9, 7.7, 5.5, 3.9)),
    "hexane": Liquid((14.9, 0.0, 0.0), 69, 28.85, "C6H14", 5, (5.6, 5.3, 4.5, 3.9)),
    "limonene": Liquid((17.2, 1.8, 4.3), 176, 39.4, "C10H16", 0, (8.4, 5.3, 7.1, 3.0)),
    "dichloromethane": Liquid((17.0, 7.3, 7.1), 40, 28.06, "CH2Cl2", 4, (3.0, 5.3, 6.3, 6.9)),
}
NUMBER = {k: i + 1 for i, k in enumerate(LIQUIDS)}
FIELDS = {1: "recommended", 2: "recommended or problematic", 3: "problematic", 4: "problematic or hazardous", 5: "hazardous", 6: "highly hazardous"}
HEAT = {k: 1000 * v.heat / molar(v.formula) for k, v in LIQUIDS.items()}                    # kJ/kg to boil
assert {k: round(HEAT[k]) for k in BOIL_KG} == {k: round(v) for k, v in BOIL_KG.items()}
assert [round(HEAT[k]) for k in ("2-propanol", "1-butanol", "butyl acetate", "heptane", "limonene", "dichloromethane")] == [663, 584, 312, 317, 289, 330]


def score(marks):
    """The mark for the whole: the fourth root of the product of the four marks."""
    return math.prod(marks) ** 0.25


SCORE = {k: round(score(v.marks), 1) for k, v in LIQUIDS.items()}
assert SCORE == {"water": 7.3, "ethanol": 6.6, "2-propanol": 6.5, "1-butanol": 6.7, "acetone": 5.9, "ethyl acetate": 6.7, "butyl acetate": 7.5, "toluene": 6.0, "heptane": 5.6, "hexane": 4.8,
                 "limonene": 5.5, "dichloromethane": 5.1}

# ------------------------------------------------------------------------------------------------ the map
SOLID, REACH = (16.0, 8.0, 12.0), 5.0                                # our invented solid and how far it lets a liquid stand


def distance(a, b):
    """How far two points of the map are from each other, with the factor of four for the first number."""
    return math.sqrt(4 * (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def blend(**parts):
    """The place of a blend from its parts by volume, given by name with _ for a space."""
    names = {k.replace("_", " "): v for k, v in parts.items()}
    total = sum(names.values())
    return tuple(sum(v * LIQUIDS[k].place[i] for k, v in names.items()) / total for i in range(3))


FAR = {k: distance(v.place, SOLID) for k, v in LIQUIDS.items()}
assert round(FAR["ethyl acetate"], 1) == 5.5 and round(FAR["ethanol"], 1) == 7.5
BEST = blend(ethyl_acetate=60, ethanol=40)
assert round(distance(BEST, SOLID), 1) == 1.4 and [round(x, 1) for x in BEST] == [15.8, 6.7, 12.1]
assert sorted(k for k in FAR if FAR[k] < REACH) == ["1-butanol", "2-propanol"] and (round(FAR["1-butanol"], 1), round(FAR["2-propanol"], 1)) == (4.4, 4.8)
# larsen2021, Table 2: distance from chlorobenzene, and whether the solids of that work dissolved (30 g/L or more)
SEARCH = [("ethoxybenzene", 2.3, True), ("anisole", 5.5, True), ("cyclohexanone", 5.7, True), ("methyl oleate", 6.2, False), ("2-ethylhexyl acetate", 7.2, False),
          ("pentyl acetate", 7.7, False), ("butyl acetate", 7.7, False)]


# ------------------------------------------------------------------------------------------------ the loop
def turns(r):
    """How often one kilogram works in all, when the share r comes back each time."""
    return 1 / (1 - r)


assert [round(turns(r), 6) for r in (0.5, 0.8, 0.9, 0.95, 0.99)] == [2, 5, 10, 20, 100]
LOSSES = {"into the air": 4, "with the product": 1, "with the waste water": 3, "in the bottom of the still": 2}      # kg of 100, invented
assert sum(LOSSES.values()) == 10
# one used kilogram, in MJ: making a new one, burning the old one, bringing it back; and the share that comes back. Both invented.
USED = {"A": {"make": 60, "burn": 20, "still": 5, "back": 0.95}, "B": {"make": 15, "burn": 10, "still": 12, "back": 0.90}}


def two_ways(name):
    """Heat for one kilogram in the next turn, in MJ: burn the old and buy new, or bring the old back and buy the rest."""
    u = USED[name]
    return u["make"] - u["burn"], u["still"] + (1 - u["back"]) * u["make"]


assert two_ways("A") == (40, 8.000000000000002) or [round(x, 6) for x in two_ways("A")] == [40, 8]
assert [round(x, 6) for x in two_ways("B")] == [5, 13.5]

# ------------------------------------------------------------------------------------------------ water against a liquid that burns
WARM_WATER = 0.00418 * 80 + HEAT["water"] / 1000                      # MJ for 1 kg from 20 degrees until it is vapour
WARM_ETHANOL = 0.1124 / molar("C2H6O") * (78.3 - 20) + HEAT["ethanol"] / 1000
MAKE = 50.0                                                           # MJ for 1 kg of new ethanol, our round number
assert (round(WARM_WATER, 2), round(WARM_ETHANOL, 2)) == (2.59, 0.98) and round(HEAT["ethanol"] / HEAT["water"], 2) == 0.37


def dry(w, for_one=WARM_WATER):
    """Heat in MJ for 1 kg of product that is the share w of a solution."""
    return (1 - w) / w * for_one


assert [float(f"{dry(w):.3g}") for w in (0.02, 0.10, 0.20)] == [127, 23.3, 10.4]


def with_loss(r):
    """MJ for one kilogram of ethanol that is boiled off, with the making of what does not come back."""
    return WARM_ETHANOL + (1 - r) * MAKE


TIE = 1 - (WARM_WATER - WARM_ETHANOL) / MAKE                          # the share back at which ethanol costs as much as water
assert round(100 * TIE, 1) == 96.8

# ------------------------------------------------------------------------------------------------ the jars
JAR_SAND, JAR_SALT, JAR_WATER, JAR_KEEPS = 50.0, 5.0, 100.0, 12.5


def fresh(n=3):
    """Way A: each of n jars gets its own water. Water that comes out in mL, and the salt in it in g."""
    out = JAR_WATER - JAR_KEEPS
    return n * out, n * JAR_SALT * out / JAR_WATER


def chain(n=3, start=JAR_WATER):
    """Way B: the same water goes through n jars."""
    v, m = start, 0.0
    for _ in range(n):
        m = (m + JAR_SALT) * (v - JAR_KEEPS) / v
        v -= JAR_KEEPS
    return v, m


WAY_A, WAY_B = fresh(), chain()
assert (round(WAY_A[0], 1), round(WAY_A[1], 1), round(WAY_A[0] / WAY_A[1])) == (262.5, 13.1, 20)
assert (round(WAY_B[0], 1), round(WAY_B[1], 1), round(WAY_B[0] / WAY_B[1], 1)) == (62.5, 10.9, 5.8)
ROW = [chain(n) for n in range(1, 8)]
assert [round(m, 1) for _, m in ROW] == [4.4, 8.0, 10.9, 12.7, 13.3, 12.2, 8.6]


# ------------------------------------------------------------------------------------------------ small drawings
def liquid(c, x0, y0, x1, y1, colour=WATER, pale=0.75):
    """A filled piece of liquid with its line on top."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(colour, pale), color=None)
    c.segment((x0, y1), (x1, y1), color=colour, width=1.0)


def glass(c, x, y, w=1.6, h=1.8, water=0.6, colour=WATER, pale=0.75):
    """A glass with its floor at (x, y) in the middle. water is the share of the height that is full."""
    if water:
        liquid(c, x - w / 2, y, x + w / 2, y + water * h, colour, pale)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.3)


def grains(c, x, y, w, h, step=0.17):
    """Sand: rings in rows, each row moved by half a step."""
    r = step * 0.42
    for i in range(int(h / step)):
        n = int(w / step) - i % 2
        for k in range(n):
            c.circle((x - (n - 1) * step / 2 + k * step, y + step * (i + 0.5)), r, fill=tint(GONE, 0.7), color=GONE, width=0.5)


def jar(c, x, y, w=1.5, h=1.7, water=0.62, sand=0.3, says=""):
    """A jar with sand on its floor and water above it, and a word below."""
    glass(c, x, y, w, h, water)
    if sand:
        grains(c, x, y + 0.02, w - 0.1, sand * h)
    if says:
        c.text((x, y - 0.3), STRUT + says, pos="center")


def sheet(c, x, y, hs, ps, cm, grid=True):
    """The map on paper: the third number to the right and the second one up, with the same scale of cm centimetres for both."""
    p = Paper(c, (x, x + (hs[1] - hs[0]) * cm), (y, y + (ps[1] - ps[0]) * cm), hs, ps)
    p.bottom(range(hs[0], hs[1] + 1, 5), "hydrogen bonds, $\\delta_\\mathrm{H}$ in $\\sqrt{\\mathrm{MPa}}$", grid=grid)
    p.left(range(ps[0], ps[1] + 1, 5), "charged ends, $\\delta_\\mathrm{P}$ in $\\sqrt{\\mathrm{MPa}}$", grid=grid)
    return p


def ring(c, p, r, colour=ROUND, fill=True, **kw):
    """A circle of the radius r, in the unit of the map, round a point (hydrogen bonds, charged ends)."""
    cm = p.at(1, 0)[0] - p.at(0, 0)[0]
    return lambda u, v: c.circle(p.at(u, v), r * cm, fill=tint(colour, 0.9) if fill else None, color=colour, width=1.1, **kw)


def beside(c, p, text, side="right", far=0.2, **kw):
    """Words beside a mark, with their edge far centimetres from its middle."""
    dx, dy = {"right": (far, 0), "left": (-far, 0), "above": (0, far), "below": (0, -far)}[side]
    c.text((p[0] + dx, p[1] + dy), STRUT + text, pos=side, gap=0, **kw)


__all__ = ["BEST", "FAR", "FIELDS", "GONE", "GREY", "HEAT", "JAR_KEEPS", "JAR_SALT", "JAR_SAND", "JAR_WATER", "LIQUIDS", "LOSSES", "MAKE", "MASS", "NUMBER", "Paper", "REACH",
           "ROUND", "ROW", "SCORE", "SEARCH", "SOLID", "TIE", "USED", "WARM_ETHANOL", "WARM_WATER", "WATER", "WAY_A", "WAY_B", "bar", "beside", "blend", "chain", "distance", "dot", "dry",
           "fresh", "glass", "grains", "jar", "liquid", "ring", "score", "sheet", "turns", "two_ways", "with_loss"]
