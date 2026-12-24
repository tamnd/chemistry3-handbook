"""The shared numbers of T1 (docs/plan/volumes/T1.md, section 3.2). A chapter takes its numbers from this file. What can be
computed is computed here, and an `assert` compares it with the plan.
"""

import math

# ------------------------------------------------------------------------------------------ table A, water and steam
# degrees Celsius: (vapour pressure in kPa, enthalpy of the liquid, enthalpy of boiling, both in kJ/kg), from an own program of
# the industrial formulation IAPWS-IF97. The pressure is computed again below.
STEAM = {10: (1.228, 42.0, 2477.2), 20: (2.339, 83.9, 2453.5), 25: (3.170, 104.8, 2441.7), 30: (4.247, 125.8, 2429.8),
         40: (7.384, 167.5, 2406.0), 50: (12.35, 209.3, 2382.0), 60: (19.95, 251.2, 2357.7), 70: (31.20, 293.0, 2333.1),
         80: (47.42, 335.0, 2308.1), 90: (70.18, 377.0, 2282.6), 100: (101.42, 419.1, 2256.5), 110: (143.4, 461.4, 2229.7),
         120: (198.7, 503.8, 2202.1), 130: (270.3, 546.4, 2173.7), 140: (361.5, 589.2, 2144.2), 150: (476.1, 632.3, 2113.7),
         180: (1003, 763.2, 2014.0), 200: (1555, 852.4, 1939.7)}
STEAM_AT_BAR = {1: (99.61, 2257.5), 2: (120.2, 2201.6), 3: (133.5, 2163.4), 5: (151.8, 2107.9), 10: (179.9, 2014.4)}
STEAM_VOLUME_100 = 1.672      # m^3 for one kilogram at 100 degrees Celsius


def p_star(celsius):
    """The vapour pressure of water in kPa, by equation 30 of IAPWS-IF97, from 0 to 350 degrees Celsius."""
    n = (1167.0521452767, -724213.16703206, -17.073846940092, 12020.82470247, -3232555.0322333, 14.91510861353,
         -4823.2657361591, 405113.40542057, -0.23855557567849, 650.17534844798)
    t = celsius + 273.15
    v = t + n[8] / (t - n[9])
    a, b, c = v * v + n[0] * v + n[1], n[2] * v * v + n[3] * v + n[4], n[5] * v * v + n[6] * v + n[7]
    return 1000 * (2 * c / (-b + math.sqrt(b * b - 4 * a * c))) ** 4


for _t, (_p, _, _) in STEAM.items():
    assert abs(p_star(_t) / _p - 1) < 6e-4, _t

# ------------------------------------------------------------------------------------------ table B, dry air
AIR = {"N2": 78.08, "O2": 20.95, "Ar": 0.93, "CO2": 0.04}                     # percent of the amount
MOLAR = {"N2": 28.014, "O2": 31.998, "Ar": 39.95, "CO2": 44.009, "H2": 2.016, "H2O": 18.015, "CH4": 16.043, "NH3": 17.031}
AIR_MOLAR = sum(AIR[g] * MOLAR[g] for g in AIR) / 100
assert round(sum(AIR.values()), 2) == 100 and round(AIR_MOLAR, 2) in (28.96, 28.97)
AIR_BY_MASS = {g: AIR[g] * MOLAR[g] / AIR_MOLAR for g in AIR}
assert [round(v, 1) for v in AIR_BY_MASS.values()] == [75.5, 23.1, 1.3, 0.1]

# ------------------------------------------------------------------------------------------ table C, enthalpies of formation
FORMATION = {"CH4": -74.87, "CO2": -393.52, "H2O": -241.83, "NH3": -45.90, "H2": 0.0, "N2": 0.0, "O2": 0.0}   # kJ/mol, gases, 25 °C
WATER_VAP_25 = 44.0                                                            # kJ/mol
assert abs(STEAM[25][2] * MOLAR["H2O"] / 1000 - WATER_VAP_25) < 0.03

# ------------------------------------------------------------------------------------------ table D, two camping gases, in bar
CAMPING_T = (-20, -10, 0, 10, 20, 30, 40)
PROPANE = (2.45, 3.45, 4.74, 6.37, 8.36, 10.79, 13.70)
BUTANE = (0.452, 0.696, 1.03, 1.48, 2.08, 2.83, 3.78)


# ------------------------------------------------------------------------------------------ table E, the ammonia loop
def loop(argon, one_pass=0.2):
    """The loop for 100 mol of fresh gas, with the share `argon` of argon in the purge. Amounts in mol."""
    purge = 1.0 / argon
    n2 = (1 - argon) * purge / 4                              # what is not argon leaves as one part of N2 and three of H2
    ammonia = 2 * (24.75 - n2)
    before = {"N2": (ammonia / 2) / one_pass, "H2": 3 * (ammonia / 2) / one_pass}
    after = {k: v * (1 - one_pass) for k, v in before.items()}
    left = (after["N2"] + after["H2"]) / (1 - argon)          # the gas after the ammonia is taken out
    recycle = left - purge
    before["Ar"] = 1.0 + argon * recycle
    return {"purge": purge, "recycle": recycle, "ammonia": ammonia, "conversion": 1 - n2 / 24.75, "before": before,
            "after": {**after, "NH3": ammonia, "Ar": argon * left}, "argon before": before["Ar"] / sum(before.values())}


LOOP = {a: loop(a / 100) for a in (2, 5, 10, 15, 20, 25)}
assert [round(LOOP[a]["purge"], 2) for a in LOOP] == [50, 20, 10, 6.67, 5, 4]
assert [round(LOOP[a]["recycle"]) for a in LOOP] == [154, 317, 390, 433, 470, 508]
assert [round(LOOP[a]["ammonia"], 1) for a in LOOP] == [25, 40, 45, 46.7, 47.5, 48]
assert [round(100 * LOOP[a]["conversion"], 1) for a in LOOP] == [50.5, 80.8, 90.9, 94.3, 96.0, 97.0]
assert [round(100 * LOOP[a]["argon before"], 1) for a in LOOP] == [1.6, 4.0, 8.2, 12.4, 16.7, 21.1]
assert {k: round(v) for k, v in LOOP[10]["after"].items()} == {"N2": 90, "H2": 270, "NH3": 45, "Ar": 40}
assert round(sum(LOOP[10]["before"].values())) == 490


# ------------------------------------------------------------------------------------------ table F, oxygen in the flue gas
def flue(excess):
    """Methane with the share `excess` of excess air (21 percent O2): the shares of O2 and CO2 in the dry gas."""
    o2 = 2 * (1 + excess)
    n2 = o2 * 79 / 21
    dry = 1 + 2 * excess + n2
    return 2 * excess / dry, 1 / dry


FLUE = {2: 9.4, 3: 14.9, 4: 21.1, 6: 35.8, 8: 55.1}                            # percent O2: percent of excess air
for _o, _e in FLUE.items():
    assert abs(100 * flue(_e / 100)[0] - _o) < 0.01
assert [round(100 * x, 2) for x in flue(0.2)] == [3.84, 9.59]

# ------------------------------------------------------------------------------------------ table G, the syrup (our round numbers)
JUICE = {"sugar": 150.0, "water": 850.0}                                       # kg/h
SYRUP = {"sugar": 150.0, "water": 150.0 * 35 / 65}
STEAM_OFF = {"water": JUICE["water"] - SYRUP["water"]}
JUICE_CP, JUICE_IN, SYRUP_OUT = 3.8, 80, 100                                   # kJ/(kg K), degrees Celsius
assert round(sum(SYRUP.values()), 1) == 230.8 and round(STEAM_OFF["water"], 1) == 769.2
