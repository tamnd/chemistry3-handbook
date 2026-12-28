"""The shared numbers of T4 (docs/plan/volumes/T4.md, section 3.2). A chapter takes its numbers from this file. What can be
computed is computed here, and an `assert` compares it with the plan. Gases are ideal gases. For reforming, shift and the
cracking of ethane the heat capacities follow the temperature, for the other reactions they stay at their value at 25 °C. So every curve from here is a
model, and the page says so.
"""

import math
import re

R = 8.314462618                                                     # J/(K mol)
FARADAY = 96485.33212                                               # C/mol
ATM = 1.01325                                                       # bar
WEIGHT = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "F": 18.998, "Na": 22.990, "S": 32.06, "Cl": 35.45, "Ca": 40.078, "P": 30.974, "Ti": 47.867, "Fe": 55.845,
          "K": 39.098}


def molar(formula):
    """The molar mass in g/mol of a formula without brackets, as CH4N2O."""
    return sum(WEIGHT[a] * int(n or 1) for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula))


# ------------------------------------------------------------------------------------------ table A, from thermo/nbs270.yaml, 25 °C and 1 bar
GAS = {  # enthalpy of formation in kJ/mol, entropy and heat capacity in J/(K mol)
    "N2": (0, 191.61, 29.12), "H2": (0, 130.68, 28.82), "O2": (0, 205.14, 29.35), "NH3": (-46.11, 192.45, 35.06), "H2O": (-241.82, 188.82, 33.58),
    "CH4": (-74.81, 186.26, 35.31), "CO": (-110.52, 197.67, 29.12), "CO2": (-393.51, 213.74, 37.11), "NO": (90.25, 210.76, 29.84), "NO2": (33.18, 240.06, 37.20),
    "SO2": (-296.83, 248.22, 39.87), "SO3": (-395.72, 256.76, 50.67), "C2H6": (-84.68, 229.60, 52.63), "C2H4": (52.26, 219.56, 43.56), "C2H2": (226.73, 200.94, 43.93),
    "CH3OH": (-200.66, 239.81, 43.89)}
REACTION = {  # what goes in has a minus sign
    "ammonia": {"NH3": 1, "N2": -0.5, "H2": -1.5}, "reforming": {"CO": 1, "H2": 3, "CH4": -1, "H2O": -1}, "shift": {"CO2": 1, "H2": 1, "CO": -1, "H2O": -1},
    "brown gas": {"NO2": 2, "NO": -2, "O2": -1}, "sulfur": {"SO3": 1, "SO2": -1, "O2": -0.5}, "ethene": {"C2H4": 1, "H2": 1, "C2H6": -1},
    "ethyne": {"C2H2": 1, "H2": 1, "C2H4": -1}, "methanol": {"CH3OH": 1, "CO": -1, "H2": -2}, "methanol from CO2": {"CH3OH": 1, "H2O": 1, "CO2": -1, "H2": -3}}


def standard(name):
    """Enthalpy in kJ/mol, entropy in J/(K mol) and heat capacity in J/(K mol) of the reaction as written."""
    return tuple(sum(n * GAS[g][k] for g, n in REACTION[name].items()) for k in range(3))


def turning(name):
    """The turning temperature in K, without the heat capacities."""
    h, s, _ = standard(name)
    return 1000 * h / s


# The heat capacity in J/(K mol) is A + B t + C t² + D t³ + E/t² with t = T/1000 K (NIST Chemistry WebBook, read on 2026-12-28): (up to
# this temperature in K, A, B, C, D, E). The row of steam begins at 500 K and is used from 25 °C on, where it gives 33.6 J/(K mol).
# For ethane the WebBook has a table and no formula: its row is our fit to the 14 values from 298.15 to 1500 K, good to 0.15 J/(K mol).
WARM = {"H2": ((1000, 33.066178, -11.363417, 11.432816, -2.772874, -0.158558), (2500, 18.563083, 12.257357, -2.859786, 0.268238, 1.977990)),
        "CO": ((1300, 25.56759, 6.096130, 4.054656, -2.671301, 0.131021),), "CO2": ((1200, 24.99735, 55.18696, -33.69137, 7.948387, -0.136638), (6000, 58.16639, 2.720074,
        -0.492289, 0.038844, -6.447293)), "CH4": ((1300, -0.703029, 108.4773, -42.52157, 5.862788, 0.678565),), "H2O": ((1700, 30.09200, 6.832514, 6.793435, -2.534480, 0.082139),),
        "C2H4": ((1200, -6.387880, 184.4019, -112.9718, 28.49593, 0.315540), (6000, 106.5104, 13.73260, -2.628481, 0.174595, -26.14469)),
        "C2H6": ((1500, -6.366589, 212.168091, -103.069262, 19.500175, 0.374805),)}


def warmed(gas, kelvin):
    """What a mole of the gas gains from 25 °C on: heat in J, and entropy in J/K."""
    heat = gain = 0
    low = 298.15
    for top, a, b, c, d, e in WARM[gas]:
        high = min(top, kelvin)
        if low < high or kelvin < 298.15:
            u, v = low / 1000, high / 1000
            heat += 1000 * (a * (v - u) + b * (v**2 - u**2) / 2 + c * (v**3 - u**3) / 3 + d * (v**4 - u**4) / 4 - e * (1 / v - 1 / u))
            gain += a * math.log(v / u) + b * (v - u) + c * (v**2 - u**2) / 2 + d * (v**3 - u**3) / 3 - e * (1 / v**2 - 1 / u**2) / 2
            low = high
        if kelvin <= top:
            break
    assert low == kelvin, (gas, kelvin)
    return heat, gain


def reaction_heat(name, celsius):
    """The heat of the reaction in kJ/mol at a temperature. Only for reactions whose gases all stand in WARM."""
    return standard(name)[0] + sum(n * warmed(g, celsius + 273.15)[0] for g, n in REACTION[name].items()) / 1000


def constant(name, celsius, capacity=True):
    """The equilibrium constant at a temperature, for a standard pressure of 1 bar. capacity: True takes heat capacities that follow the
    temperature where the table WARM has them, "fixed" takes those of 25 °C, False takes none.
    """
    h, s, c = standard(name)
    t = celsius + 273.15
    if capacity is True and all(g in WARM for g in REACTION[name]):
        gains = [(n, warmed(g, t)) for g, n in REACTION[name].items()]
        heat, entropy = (sum(n * w[k] for n, w in gains) for k in (0, 1))
    else:
        c = c if capacity else 0
        heat, entropy = c * (t - 298.15), c * math.log(t / 298.15)
    return math.exp(-(1000 * h + heat - t * (s + entropy)) / (R * t))


def root(f, a, b):
    """The place between a and b at which f changes its sign, by halving."""
    up = f(a) > 0
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if (f(m) > 0) == up else (a, m)
    return (a + b) / 2


for name, h, s, t1 in (("ammonia", -46.1, -99.4, 464), ("reforming", 206.1, 214.6, 960), ("shift", -41.2, -42.1, 979), ("brown gas", -114.1, -146.5, 779),
                       ("sulfur", -98.9, -94.0, 1052), ("ethene", 136.9, 120.6, 1135), ("ethyne", 174.5, 112.1, 1557), ("methanol", -90.1, -219.2, 411),
                       ("methanol from CO2", -49.0, -177.2, 276)):
    got = standard(name)
    assert abs(got[0] - h) < 0.06 and abs(got[1] - s) < 0.06 and round(turning(name)) == t1, (name, got, turning(name))


# ------------------------------------------------------------------------------------------ table B, ammonia
def ammonia(celsius, bar, capacity=True):
    """Share of ammonia in the moles at equilibrium, from one part of nitrogen and three of hydrogen."""
    k = constant("ammonia", celsius, capacity) * bar * 0.25 ** 0.5 * 0.75 ** 1.5
    return root(lambda y: y - k * (1 - y) ** 2, 0, 1)


MEASURED_400_100 = 0.2491                                           # data/P2/larson-dodge-1923, 400 °C and 100 atm
TABLE_B = {350: (7.4, 17.6, 24.5, 35.7, 47.3, 54.0), 400: (3.7, 9.7, 14.5, 23.3, 34.1, 41.0), 450: (1.9, 5.4, 8.4, 14.6, 23.3, 29.5), 500: (1.1, 3.1, 5.0, 9.1, 15.5, 20.5)}
PRESSURES = (10 * ATM, 30 * ATM, 50 * ATM, 100 * ATM, 200, 300)
for celsius, row in TABLE_B.items():
    for bar, y in zip(PRESSURES, row, strict=True):
        assert abs(100 * ammonia(celsius, bar) - y) < 0.06, (celsius, bar, 100 * ammonia(celsius, bar))
assert round(100 * ammonia(600, 100 * ATM), 1) == 3.6 and round(100 * ammonia(400, 100 * ATM, False), 1) == 34.5 and round(standard("ammonia")[2], 1) == -22.7


# ------------------------------------------------------------------------------------------ table C, synthesis gas
def reformer(celsius, bar, steam):
    """For one mole of methane and `steam` moles of steam at equilibrium: (methane that has reacted, carbon dioxide, hydrogen)."""
    k1, k2 = constant("reforming", celsius), constant("shift", celsius)

    def shifted(x):
        return root(lambda z: z * (3 * x + z) - k2 * (x - z) * (steam - x - z), 0, min(x, steam - x))

    def miss(x):
        z = shifted(x)
        return (x - z) * (3 * x + z) ** 3 * bar ** 2 - k1 * (1 - x) * (steam - x - z) * (1 + steam + 2 * x) ** 2

    x = root(miss, 1e-9, 1 - 1e-9)
    return x, shifted(x), 3 * x + shifted(x)


assert [round(reformer(t, 25, 3)[0], 2) for t in (750, 850, 900)] == [0.56, 0.80, 0.89]
assert [round(reformer(850, 25, s)[0], 2) for s in (2, 4)] == [0.69, 0.87] and round(reformer(850, 1, 3)[0], 2) == 1
assert [float(f"{constant('shift', t):.2g}") for t in (400, 850)] == [12, 0.91] and round(constant("shift", 200)) == 236 and round(constant("shift", 350), 1) == 21.1
assert round(constant("reforming", 850)) == 524 and [round(constant("reforming", 850, how)) for how in ("fixed", False)] == [1171, 42] and round(reaction_heat("reforming", 850)) == 227


# ------------------------------------------------------------------------------------------ table D, sulfur dioxide
def trioxide(celsius, bar=1.0, so2=0.10, o2=0.11):
    """Share of the sulfur dioxide that is trioxide at equilibrium. so2 and o2 are the shares in the gas that goes in."""
    k = constant("sulfur", celsius)
    return root(lambda x: x / ((1 - x) * math.sqrt((o2 - so2 * x / 2) / (1 - so2 * x / 2) * bar)) - k, 1e-9, 1 - 1e-9)


for celsius, x in {400: 0.992, 420: 0.987, 450: 0.974, 500: 0.928, 550: 0.838, 600: 0.699, 650: 0.534, 700: 0.377}.items():
    assert abs(trioxide(celsius) - x) < 0.0006, (celsius, trioxide(celsius))

# ------------------------------------------------------------------------------------------ table E, what the world makes, million tonnes: (amount, year)
WORLD = {"ammonia": (240, "2023"), "ethene": (234, "2025"), "chlorine": (112, "2025"), "phosphate rock": (240, "2024"), "sulfur": (85, "2024"), "potash as K2O": (48, "2024"),
         "titanium dioxide, capacity": (9.9, "2025")}               # the writer of a chapter opens the source of each one (plan, table E)

# ------------------------------------------------------------------------------------------ table F, one tonne by the equation
BURN_METHANE = -(GAS["CO2"][0] + 2 * GAS["H2O"][0] - GAS["CH4"][0])  # kJ/mol, the water leaves as a gas
NH3, CL2, H3PO4 = molar("NH3"), molar("Cl2"), molar("H3PO4")
AMMONIA = {"methane": 7 / 16 * BURN_METHANE / NH3, "co2": 7 / 16 * molar("CO2") / NH3, "lhv": (1.5 * -GAS["H2O"][0] + GAS["NH3"][0]) / NH3, "modern": 28.0}  # GJ/t and t/t
AMMONIA["co2 of a plant"] = AMMONIA["modern"] / BURN_METHANE * molar("CO2")
assert (round(AMMONIA["methane"], 1), round(AMMONIA["co2"], 2), round(AMMONIA["lhv"], 1), round(AMMONIA["co2 of a plant"], 2)) == (20.6, 1.13, 18.6, 1.54)


def power(volts, tonnes=1.0):
    """The electricity in kWh for some tonnes of chlorine at a cell voltage."""
    return volts * 2 * FARADAY / CL2 * 1e6 / 3.6e6 * tonnes


CHLORINE = {"salt": 2 * molar("NaCl") / CL2, "caustic": 2 * molar("NaOH") / CL2, "hydrogen kg": 1000 * molar("H2") / CL2, "kWh": power(2.19)}
assert (round(CHLORINE["salt"], 2), round(CHLORINE["caustic"], 2), round(CHLORINE["hydrogen kg"]), round(CHLORINE["kWh"], -1)) == (1.65, 1.13, 28, 1660)
ACID, SODA, UREA, APATITE, GYPSUM = molar("H2SO4"), molar("Na2CO3"), molar("CH4N2O"), molar("Ca5P3O12F"), molar("CaSO4") + 2 * molar("H2O")
ETHENE, PHENOL, METHANOL, ACETIC = molar("C2H4"), molar("C6H6O"), molar("CH4O"), molar("C2H4O2")
TONNE = {  # tonnes for one tonne: (what, for what, computed, plan)
    "nitric acid from ammonia": (NH3 / molar("HNO3"), 0.27), "urea from ammonia": (2 * NH3 / UREA, 0.57), "urea from CO2": (molar("CO2") / UREA, 0.73),
    "water with urea": (molar("H2O") / UREA, 0.30), "sulfuric acid from sulfur": (WEIGHT["S"] / ACID, 0.33), "soda from salt": (2 * molar("NaCl") / SODA, 1.10),
    "soda from limestone": (molar("CaCO3") / SODA, 0.94), "calcium chloride with soda": (molar("CaCl2") / SODA, 1.05), "phosphoric acid from apatite": (APATITE / (3 * H3PO4), 1.72),
    "phosphoric acid from sulfuric acid": (5 * ACID / (3 * H3PO4), 1.67), "phosphogypsum": (5 * GYPSUM / (3 * H3PO4), 2.93), "ethene from ethane": (molar("C2H6") / ETHENE, 1.07),
    "hydrogen with ethene": (molar("H2") / ETHENE, 0.072), "ethylene oxide from ethene": (ETHENE / molar("C2H4O"), 0.64), "phenol from cumene": (molar("C9H12") / PHENOL, 1.28),
    "propanone with phenol": (molar("C3H6O") / PHENOL, 0.62), "methanol from hydrogen": (3 * molar("H2") / METHANOL, 0.19), "methanol from CO2": (molar("CO2") / METHANOL, 1.37),
    "water with methanol": (molar("H2O") / METHANOL, 0.56), "acetic acid from methanol": (METHANOL / ACETIC, 0.53), "acetic acid from CO": (molar("CO") / ACETIC, 0.47)}
for name, (got, plan) in TONNE.items():
    assert abs(got - plan) < (0.0006 if plan < 0.1 else 0.0051), (name, got, plan)
TONNE = {name: got for name, (got, _) in TONNE.items()}
SULFUR_HEAT = (296.83 + 98.9 + 132) / ACID                          # GJ/t, three steps of I1 10.5: burn, trioxide, with water
ETHENE_HEAT = standard("ethene")[0] / ETHENE                        # GJ/t
assert round(SULFUR_HEAT, 1) == 5.4 and round(ETHENE_HEAT, 1) == 4.9


# ------------------------------------------------------------------------------------------ tables G and H, ethane and methanol
def ethane(celsius, bar=2.0, steam=0.0):
    """Share of the ethane that is ethene at equilibrium, with some moles of steam for each mole of ethane."""
    k = constant("ethene", celsius)
    return root(lambda x: x * x * bar - k * (1 - x) * (1 + x + steam), 0, 1)


def methanol(celsius, bar, carbon="CO"):
    """Share of the carbon that is methanol at equilibrium, from CO with 2 H2 or from CO2 with 3 H2."""
    if carbon == "CO":
        k = constant("methanol", celsius) * bar ** 2
        return root(lambda x: x * (3 - 2 * x) ** 2 - k * (1 - x) * (2 - 2 * x) ** 2, 0, 1)
    k = constant("methanol from CO2", celsius) * bar ** 2
    return root(lambda x: x * x * (4 - 2 * x) ** 2 - k * (1 - x) * (3 - 3 * x) ** 3, 0, 1)


for celsius, row in {700: (0.31, 0.35, 0.39), 800: (0.59, 0.65, 0.68), 850: (0.73, 0.77, 0.80), 900: (0.83, 0.86, 0.88)}.items():
    assert all(abs(ethane(celsius, steam=s) - x) < 0.0051 for s, x in zip((0, 0.5, 1), row, strict=True)), (celsius, [ethane(celsius, steam=s) for s in (0, 0.5, 1)])
for celsius, bar, x, y in ((200, 50, 0.80, 0.33), (250, 50, 0.52, 0.21), (250, 100, 0.71, 0.32), (300, 50, 0.19, 0.13), (350, 300, 0.49, 0.32)):
    assert abs(methanol(celsius, bar) - x) < 0.0051 and abs(methanol(celsius, bar, "CO2") - y) < 0.0051, (celsius, bar)

assert round(constant("ethene", 850), 2) == 2.24 and round(root(lambda t: constant("ethene", t) - 1, 600, 1000)) == 794 and round(reaction_heat("ethene", 850), 1) == 143.9

# ------------------------------------------------------------------------------------------ table I, real plants (plan, table I; the writer opens each source)
PLANTS = {"ammonia GJ/t": (27, 36), "ethene t CO2/t": (1.0, 1.6), "caustic soda kWh/t": 2500}
