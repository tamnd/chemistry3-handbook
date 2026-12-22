"""Shared by the figures of P2, Chapter 3, Section 6: the price of a substance, which is the enthalpy that takes one mole of it
apart into single atoms in the gas (kJ/mol), from thermo/nbs270.yaml. Each number of the text is checked here."""

from _p2_03 import dh, hf

ATOM = {"C": hf("C(g)"), "H": hf("H(g)"), "O": hf("O(g)")}


def price(species, **atoms):
    return sum(n * ATOM[e] for e, n in atoms.items()) - hf(species)


CH4 = price("CH4(g)", C=1, H=4)
O2 = price("O2(g)", O=2)
CO2 = price("CO2(g)", C=1, O=2)
H2O = price("H2O(g)", H=2, O=1)
H2 = price("H2(g)", H=2)
UP, DOWN = CH4 + 2 * O2, CO2 + 2 * H2O
assert [round(x, 2) for x in (CH4, O2, CO2, H2O, H2)] == [1663.37, 498.34, 1608.53, 926.93, 435.94]
assert (round(UP, 2), round(DOWN, 2), round(UP - DOWN, 2)) == (2660.05, 3462.39, -802.34)
assert abs(UP - DOWN - dh({"CH4(g)": 1, "O2(g)": 2}, {"CO2(g)": 1, "H2O(g)": 2})) < 1e-9
# the price of one shared electron pair, over all pairs of the molecule
PAIR = {"CH4": CH4 / 4, "O2": O2 / 2, "CO2": CO2 / 4, "H2O": H2O / 2}
assert [round(x, 1) for x in PAIR.values()] == [415.8, 249.2, 402.1, 463.5]
assert round(DOWN / 8, 2) == 432.80 and round(4 * (DOWN / 8 - O2 / 2), 1) == 734.5 and round(4 * (DOWN / 8 - CH4 / 4), 1) == 67.8
