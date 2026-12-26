"""The shared numbers of T3 (docs/plan/volumes/T3.md, section 3.2). A chapter takes its numbers from this file. What can be
computed is computed here, and an `assert` compares it with the plan. "our" means our round numbers, and the page says so.
"""

import math
import re

WEIGHT = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "F": 18.998, "Na": 22.990, "Al": 26.982, "S": 32.06, "Cl": 35.45, "K": 39.098, "Cr": 51.996}


def molar(formula):
    """The molar mass in g/mol of a formula without brackets, as C13H18O2."""
    return sum(WEIGHT[a] * int(n or 1) for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula))


# ------------------------------------------------------------------------------------------ table A, the two roads of the milestone
IBUPROFEN = molar("C13H18O2")
# in: the sum of all formulas that go in, as one formula. steps: EPA award page. solvent in kg, share that comes back, heat in MJ: our
ROADS = {"older": {"in": molar("C20H42NO10ClNa"), "steps": 6, "solvent": 30.0, "back": 0.80, "heat": 90.0},
         "newer": {"in": molar("C15H22O4"), "steps": 3, "solvent": 12.0, "back": 0.80, "heat": 45.0}}
STEP = 0.90                                                         # yield of each step, our
CLIMATE = {"reagent": 2.0, "solvent": 2.0, "burn": 2.4, "heat": 0.07}   # kg CO2e for 1 kg, 1 kg, 1 kg and 1 MJ, our


def road(name, step=STEP, **other):
    """The account of 1 kg of ibuprofen on one road. other changes an input: in, steps, solvent, back or heat."""
    r = {**ROADS[name], **other}
    ae, y = IBUPROFEN / r["in"], step ** r["steps"]
    feed, lost = 1 / (ae * y), r["solvent"] * (1 - r["back"])
    parts = (feed * CLIMATE["reagent"], lost * (CLIMATE["solvent"] + CLIMATE["burn"]), r["heat"] * CLIMATE["heat"])
    return {"ae": ae, "yield": y, "feed": feed, "e": feed - 1, "lost": lost, "parts": parts, "climate": sum(parts)}


OLD, NEW = road("older"), road("newer")
assert (round(IBUPROFEN, 1), round(ROADS["older"]["in"], 1), round(ROADS["newer"]["in"], 1)) == (206.3, 515.0, 266.3)
assert (round(100 * OLD["ae"], 1), round(100 * NEW["ae"], 1)) == (40.1, 77.5) and (round(100 * OLD["yield"], 1), round(100 * NEW["yield"], 1)) == (53.1, 72.9)
assert (round(OLD["feed"], 2), round(NEW["feed"], 2)) == (4.70, 1.77) and (round(OLD["lost"], 1), round(NEW["lost"], 1)) == (6.0, 2.4)
assert [round(p, 1) for p in OLD["parts"]] == [9.4, 26.4, 6.3] and [round(p, 1) for p in NEW["parts"]] == [3.5, 10.6, 3.2]
assert (round(OLD["climate"], 1), round(NEW["climate"], 1)) == (42.1, 17.3)
LEVERS = {"95 % of the solvent back": road("older", back=0.95), "half the solvent": road("older", solvent=15.0), "atom economy of the newer road": road("older", **{"in": ROADS["newer"]["in"]}),
          "half the heat": road("older", heat=45.0), "95 % yield in each step": road("older", step=0.95)}
assert [round(OLD["climate"] - v["climate"] + 1e-6, 1) for v in LEVERS.values()] == [19.8, 13.2, 4.5, 3.2, 2.6]
assert round(road("older", back=1.0)["climate"], 1) == 15.7 and abs(road("newer", back=0.33)["climate"] - OLD["climate"]) < 0.3

# ------------------------------------------------------------------------------------------ table B, heat to boil, kJ/mol (nistwebbook2026)
BOIL = {"water": (40.65, "H2O"), "ethanol": (38.56, "C2H6O"), "acetone": (29.1, "C3H6O"), "ethyl acetate": (31.94, "C4H8O2"), "toluene": (33.18, "C7H8"), "hexane": (28.85, "C6H14")}
BOIL_KG = {k: 1000 * h / molar(f) for k, (h, f) in BOIL.items()}     # kJ/kg
assert [round(v) for v in BOIL_KG.values()] == [2256, 837, 501, 363, 360, 335]

# ------------------------------------------------------------------------------------------ table C, factors of the UK government for 2025, kg CO2e
UK = {"electricity, 1 kWh": 0.177, "lorry, 1 t over 1 km": 0.1016, "car, 1 km": 0.167, "tap water, 1 m3": 0.191, "HFC-134a, 1 kg": 1300, "clothing in a landfill, 1 kg": 0.497,
      "clothing, new, 1 kg": 22.31, "clothing, used again, 1 kg": 0.152, "PET, new, 1 kg": 3.86, "PET, from old PET, 1 kg": 2.21, "glass, new, 1 kg": 1.40, "paper, new, 1 kg": 1.35,
      "mixed plastics, new, 1 kg": 3.17}
WEEK = {"plastic": (0.120, UK["mixed plastics, new, 1 kg"]), "glass": (0.300, UK["glass, new, 1 kg"]), "paper": (0.200, UK["paper, new, 1 kg"])}     # kg in a week, our
assert [round(m * f, 2) for m, f in WEEK.values()] == [0.38, 0.42, 0.27]

# ------------------------------------------------------------------------------------------ table D, the ladder of Sheldon 2018: tonnes a year, E without water
LADDER = {"oil refining": ((1e6, 1e8), (None, 0.1)), "bulk chemicals": ((1e4, 1e6), (1, 5)), "fine chemicals": ((1e2, 1e4), (5, 50)), "medicines": ((10, 1e3), (25, 100))}

# ------------------------------------------------------------------------------------------ table E, a small system with a loop, our
OWN, STEEL_FOR_KWH, KWH_FOR_STEEL, KWH, STEEL = 0.10, 0.010, 2.0, 4.0, 0.50


def rounds(n):
    """Electricity in kWh and steel in kg for one product after n rounds of the loop."""
    e, s = KWH, STEEL
    te, ts = e, s
    for _ in range(n):
        e, s = OWN * e + KWH_FOR_STEEL * s, STEEL_FOR_KWH * e
        te, ts = te + e, ts + s
    return te, ts


LOOP = rounds(60)
assert [round(rounds(n)[0], 2) for n in range(4)] == [4.0, 5.40, 5.62, 5.67] and (round(LOOP[0], 2), round(LOOP[1], 3)) == (5.68, 0.557)
assert round(0.4 * LOOP[0] + 1.6 * LOOP[1] + 0.1, 2) == 3.26 and round(0.4 * KWH + 1.6 * STEEL + 0.1, 1) == 2.5

# ------------------------------------------------------------------------------------------ table F, 1055 substances of the UCI set, ready in 28 days
READY, ALL = 356, 1055
SIGNS = {"a halogen atom": (232, 6.0, 41.6), "a carbon with four carbon neighbours": (149, 6.7, 38.2), "a nitro group on a ring": (63, 3.2, 35.7), "an ester on a benzene ring": (30, 73.3, 32.6),
         "no ring at all": (357, 54.1, 23.4)}                       # how many have it, percent ready with it, percent ready without it
RULE_YES, RULE_RIGHT = 387, 263
assert round(100 * READY / ALL, 1) == 33.7 and round(100 * RULE_RIGHT / READY) == 74
RULE_CLEARS = ALL - READY - (RULE_YES - RULE_RIGHT)
assert round(100 * RULE_CLEARS / (ALL - READY)) == 82 and round(100 * (RULE_RIGHT + RULE_CLEARS) / ALL, 1) == 79.4 and round(100 * (ALL - READY) / ALL, 1) == 66.3
for _n, _with, _without in SIGNS.values():                          # the two shares of each sign give all 356 again
    assert abs(_n * _with / 100 + (ALL - _n) * _without / 100 - READY) < 1.0

# ------------------------------------------------------------------------------------------ table G, bags of the report of 2011: grams, items in one bag
BAGS = {"thin plastic": (8.12, 5.88), "cotton": (183.11, 10.59)}
ITEMS = 483
BAG_MASS = {k: g * ITEMS / n for k, (g, n) in BAGS.items()}          # grams for one month
assert round(BAG_MASS["cotton"] / BAG_MASS["thin plastic"], 1) == 12.5
USES = {"once": 131, "40 % again as a bin liner": 173, "all again as a bin liner": 327, "used three times": 393}

# ------------------------------------------------------------------------------------------ the home lab of chapter 3, our model
SAND, SALT, WATER_IN, KEPT = 100.0, 10.0, 100.0, 0.25
GOT = SALT * (WATER_IN - KEPT * SAND) / WATER_IN
assert round(GOT, 1) == 7.5 and round((SAND + SALT + WATER_IN - GOT) / GOT) == 27 and round((SAND + SALT - GOT) / GOT, 1) == 13.7 and round((SALT - GOT) / GOT, 2) == 0.33


def right_alarms(finds, clears, share):
    """The share of the alarms that are right, when `share` of all things are harmful."""
    good = finds * share
    return good / (good + (1 - clears) * (1 - share))


assert round(right_alarms(0.8, 0.8, 0.1), 2) == 0.31
assert math.isclose(sum(OLD["parts"]), OLD["climate"])
