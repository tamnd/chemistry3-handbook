"""Shared by the figures of P2, Chapter 12, sections 5 and 6: the numbers of aluminium and of hydrogen.

Energies of formation, enthalpies and entropies come from thermo/nbs270.yaml. The voltages in a cell, the energies of
the plants and the 0.39 kWh of the melt come from the report of the US Department of Energy (doe2007), the numbers for
electrolysers from its page of 2026 (doe2026).
"""

import math

from _p2_12_push import F, M_AL

KWH = 3.6e6                                                                  # J
CARBON, BATH = "#4A4A4F", "#E8C26A"

# ---------------------------------------------------------------------------- one kilogram of aluminium
Q_AL = 1000 / M_AL * 3 * F                                                   # C
assert round(Q_AL / 3600, -1) == 2980 and round(Q_AL / 1e7, 2) == 1.07 and round(1000 / M_AL, 1) == 37.1
assert round(1000 / 63.546 * 2 * F / 3600, -1) == 840                        # copper, A h for 1 kg


def kwh(volt, q=Q_AL):
    return q * volt / KWH


# 2 Al2O3 + 3 C -> 4 Al + 3 CO2, kJ and J/K; the voltage without and with carbon, then at 960 C
G = 3 * -394.36 - 2 * -1582.3
H, S = 3 * -393.51 - 2 * -1675.7, 4 * 28.33 + 3 * 213.74 - 2 * 50.92 - 3 * 5.74
E_ALONE, E_CARBON, E_HOT = 2 * 1582.3e3 / (12 * F), G * 1e3 / (12 * F), (H - 1.23315 * S) * 1e3 / (12 * F)
assert (round(E_ALONE, 2), round(E_CARBON, 2), round(E_HOT, 2)) == (2.73, 1.71, 1.20)
assert (round(G), round(H), round(S), round(H - 1.23315 * S)) == (1982, 2171, 635, 1387)
assert round(kwh(E_CARBON), 1) == 5.1                                        # 5.11 in the report
PARTS = (("reaction", 1.20), ("getting across\nthe surfaces", 0.60), ("bath", 1.75), ("carbon above\nand below", 0.75),
         ("wires", 0.30))
assert abs(sum(v for _, v in PARTS) - 4.60) < 1e-9
assert round(kwh(4.60), 1) == 13.7 and round(kwh(1.20), 1) == 3.6 and round(kwh(4.60) / 0.96, 1) == 14.3
assert round(13.0 * 0.96 * KWH / Q_AL, 1) == 4.2
assert round(500e3 * 86400 / Q_AL, -1) == 4030 and round(0.96 * 500e3 * 86400 / Q_AL, -1) == 3870
assert round(0.014 * kwh(4.60), 2) == 0.19 and round(0.014 * kwh(4.60) / 0.010) == 19
assert round(3 * 12.011 / (4 * M_AL), 2) == 0.33 and round(3 * 44.009 / (4 * M_AL), 2) == 1.22

# ---------------------------------------------------------------------------- one kilogram of hydrogen
Q_H2 = 1000 / 2.016 * 2 * F
assert [round(kwh(v, Q_H2), 1) for v in (1.229, 1.48, 1.8, 1.9)] == [32.7, 39.4, 47.9, 50.5]
STEAM = 241.82 / 2.016 / 3.6                                                 # kWh of heat when 1 kg burns to steam
assert round(STEAM, 1) == 33.3 and round(STEAM / 0.61, 1) == 54.6 and round(0.61 * 0.60 * 100) == 37

E_REST, E_STATUS, J_STATUS = 1.229, 1.90, 2.0                                # V, V, A/cm2: status of 2022
SLOPE, J0 = 0.060, 1e-6                                                      # V for each factor of ten; A/cm2; our choice
R_CELL = (E_STATUS - E_REST - SLOPE * math.log10(J_STATUS / J0)) / J_STATUS  # ohm cm2, so that the curve meets the point
assert round(R_CELL, 2) == 0.15


def surfaces(j):
    return E_REST + SLOPE * math.log10(max(j, 1e-6) / J0)


def cell(j):
    return surfaces(j) + R_CELL * j


assert abs(cell(2.0) - 1.9) < 1e-9 and round(surfaces(2.0) - E_REST, 2) == 0.38 and round(2 * R_CELL, 2) == 0.29
