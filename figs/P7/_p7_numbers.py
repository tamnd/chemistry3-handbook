"""The shared numbers of P7 (docs/plan/volumes/P7.md, section 3.2): each table is computed here from the constants, and an
`assert` compares it with the plan. A chapter takes its numbers from this file.
"""

import math

F, R, T = 96485.33212, 8.314462618, 298.15       # C/mol, J/(mol K), K
E_CHARGE, N_A = 1.602176634e-19, 6.02214076e23   # C, 1/mol
K_B = 1.380649e-23                               # J/K
EPS_0 = 8.8541878188e-12                         # F/m
EPS_R = 78.4                                     # water at 25 degrees Celsius
RHO = 997.05                                     # kg/m^3, water at 25 degrees Celsius
LN10 = math.log(10)


# ------------------------------------------------------------------------------------------ table A, the volts of heat
def heat(celsius=25.0):
    """RT/F in volts."""
    return R * (273.15 + celsius) / F


assert round(1000 * heat(), 3) == 25.693 and round(1 / heat(), 2) == 38.92
TENFOLD = {c: 1000 * LN10 * heat(c) for c in (0, 18, 25, 37, 60)}           # mV
assert [round(v, 2) for v in TENFOLD.values()] == [54.20, 57.77, 59.16, 61.54, 66.10]

# ------------------------------------------------------------------------------------------ table B, ions in water
MOLAR = {"H+": 350, "OH-": 192, "Cl-": 75.5, "K+": 74.5, "NO3-": 70.6, "Ag+": 63.5, "Na+": 50.9, "Ac-": 40.8}  # 1e-4 S m^2/mol


def mobility(ion):
    """In m^2/(V s), for an ion with one charge."""
    return MOLAR[ion] * 1e-4 / F


def diffusion(ion):
    """In m^2/s, for an ion with one charge."""
    return mobility(ion) * heat()


assert [round(mobility(i) * 1e8, 2) for i in MOLAR] == [36.27, 19.90, 7.83, 7.72, 7.32, 6.58, 5.28, 4.23]
assert [round(diffusion(i) * 1e9, 2) for i in MOLAR] == [9.32, 5.11, 2.01, 1.98, 1.88, 1.69, 1.36, 1.09]


# ------------------------------------------------------------------------------------------ table C, the cloud
def cloud(i_m):
    """The Debye length in metres for the ionic strength i_m in mol/kg."""
    return math.sqrt(EPS_R * EPS_0 * R * T / (2 * F**2 * i_m * RHO))


def cloud_capacitance(i_m, volts=0.0):
    """The cloud at a flat sheet, in F/m^2, for a salt of ions with one charge each. volts: the potential of the sheet."""
    return EPS_R * EPS_0 / cloud(i_m) * math.cosh(volts / (2 * heat()))


assert round(cloud(1) * 1e9, 3) == 0.304 and round(cloud(0.1) * 1e9, 3) == 0.963
assert [round(100 * cloud_capacitance(i), 1) for i in (1e-4, 1e-3, 1e-2, 0.1)] == [2.3, 7.2, 22.8, 72.1]
A_LIMIT = E_CHARGE**2 / (8 * math.pi * EPS_R * EPS_0 * K_B * T * cloud(1)) / LN10
B_SIZE = 1e-9 / cloud(1)                                                     # 1/nm
assert round(A_LIMIT, 3) == 0.510 and round(B_SIZE, 3) == 3.284


# ------------------------------------------------------------------------------------------ table D, one electron
def butler_volmer(volts, alpha=0.5, celsius=25.0):
    """j/j0 for the overpotential in volts. Positive is the oxidation."""
    u = volts / heat(celsius)
    return math.exp((1 - alpha) * u) - math.exp(-alpha * u)


assert [float(f"{butler_volmer(v / 1000):.3g}") for v in (5, 10, 20, 50, 100, 200)] == [0.195, 0.392, 0.798, 2.27, 6.86, 49.0]
assert round(2000 * LN10 * heat()) == 118


# ------------------------------------------------------------------------------------------ table E, the partner
def cottrell(seconds, c=1.0, d=7e-10, z=1):
    """The current density in A/m^2 after a step of the voltage, for c in mol/m^3 (that is mmol/L)."""
    return z * F * c * math.sqrt(d / (math.pi * seconds))


assert [float(f"{100 * cottrell(t):.3g}") for t in (0.01, 0.1, 1, 10, 100)] == [1440, 455, 144, 45.5, 14.4]    # uA/cm^2

__all__ = ["A_LIMIT", "B_SIZE", "EPS_0", "EPS_R", "E_CHARGE", "F", "K_B", "LN10", "MOLAR", "N_A", "R", "RHO", "T", "TENFOLD",
           "butler_volmer", "cloud", "cloud_capacitance", "cottrell", "diffusion", "heat", "mobility"]
