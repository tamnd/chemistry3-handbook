"""Real gases for Chapter 13: single values of the molar volume from the NIST WebBook (webbook2026), and the equation of
van der Waals with constants from the critical point of each gas (values of the same site)."""

import math

R = 0.0831446261815324                                  # L bar/(mol K)
T = 300                                                 # K

# bar: L/mol at 300 K; at 100 bar and above carbon dioxide is a liquid, so it is not here
VOLUME = {
    "N2": {1: 24.9390, 50: 0.497182, 100: 0.250735, 200: 0.131805, 400: 0.0778612, 600: 0.0616724, 800: 0.0538214, 1000: 0.0490702},
    "CO2": {1: 24.8219, 10: 2.36874, 20: 1.11643, 30: 0.694429, 40: 0.478550, 50: 0.342760, 60: 0.241400},
}
# carbon dioxide, (K, bar): L/mol
HOT = {(400, 1): 33.1978, (400, 10): 3.26543, (400, 100): 0.27246, (400, 400): 0.0654826, (600, 1): 49.8737, (600, 10): 4.97573,
       (600, 100): 0.489318, (600, 400): 0.127344, (900, 1): 74.8425, (900, 10): 7.49516, (900, 100): 0.761955, (900, 400): 0.205025}
CRITICAL = {"N2": (126.19, 33.978), "CO2": (304.18, 73.80)}                      # K, bar


def factor(p, v, t=T):
    """p V_m/(R T): the room that the gas takes, over the room by the law."""
    return p * v / (R * t)


def constants(gas):
    """a in L^2 bar/mol^2 and b in L/mol."""
    t, p = CRITICAL[gas]
    return 27 * (R * t) ** 2 / (64 * p), R * t / (8 * p)


def waals(v, a, b, t=T):
    """The pressure in bar at the molar volume v."""
    return R * t / (v - b) - a / v ** 2


A, B = constants("CO2")
assert (round(A, 2), round(B, 4)) == (3.66, 0.0428)
assert [round(factor(p, VOLUME["N2"][p]), 3) for p in (100, 400, 1000)] == [1.005, 1.249, 1.967]
assert [round(factor(p, VOLUME["CO2"][p]), 3) for p in (10, 40, 60)] == [0.950, 0.767, 0.581]
assert (round(waals(0.47855, A, B), 1), round(R * T / 0.47855, 1)) == (41.3, 52.1)
assert math.isclose(waals(3 * B, A, B, 304.18), 73.80, rel_tol=1e-9)             # the critical point, a second way
