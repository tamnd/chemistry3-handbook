"""The numbers of P2, Section 11.5: voltage, Gibbs energy and equilibrium constant. Each printed number has an assert."""

import math
from pathlib import Path

import yaml
from _p2_11_table import _NBS, E0, RT, F, gibbs

VOLT10 = RT * math.log(10) / F                                               # V for a factor of ten in K, z = 1
assert round(1000 * RT / F, 2) == 25.69 and round(1000 * VOLT10, 2) == 59.16

# ---------------------------------------------------------------------------- zinc and copper, two ways
DG = gibbs({"Zn^2+(aq)": 1, "Cu(cr)": 1}) - gibbs({"Zn(cr)": 1, "Cu^2+(aq)": 1})
DH = _NBS["Zn^2+(aq)"]["dfH"] - _NBS["Cu^2+(aq)"]["dfH"]
DS = sum(s * _NBS[n]["S"] for n, s in (("Zn^2+(aq)", 1), ("Cu(cr)", 1), ("Zn(cr)", -1), ("Cu^2+(aq)", -1)))
assert (round(DG, 2), round(DH, 2), round(DG - DH, 1)) == (-212.55, -218.66, 6.1)
assert round(DS, 1) == -21.0 and abs(DH - 298.15 * DS / 1000 - DG) < 0.2     # the rounding of the table
assert round(2 * F * 1.10 / 1000) == 212 and round(2 * F) == 192971 and round(-1000 * DG / (1000 * 9.81), 1) == 21.7
assert round(65.49e3 / (2 * F), 3) == 0.339
assert round(-1000 * DG / 218660, 3) == 0.972

# ---------------------------------------------------------------------------- areas
E_AG = E0["Ag"] - E0["Cu"]
assert round(2 * F * 0.460 / 1000, 1) == 88.8 and round(4 * F * 0.460 / 1000, 1) == 177.5
E_FE = (E0["Fe3"] + 2 * E0["Fe"]) / 3
assert round(E_FE, 3) == -0.016 and round((0.769 - 2 * 0.409) / 3, 3) == -0.016 and round(0.769 - 0.409, 3) == 0.360
assert abs(E_FE + 1000 * (_NBS["Fe(cr)"]["dfG"] - _NBS["Fe^3+(aq)"]["dfG"]) / (3 * F)) < 1e-9
assert round(E0["Fe3"] - E0["Fe"], 2) == 1.18

# ---------------------------------------------------------------------------- equilibrium constants
K_ZN = math.exp(-1000 * DG / RT)
assert f"{K_ZN:.1e}" == "1.7e+37" and f"{math.exp(2 * F * 1.1015 / RT):.1e}" == "1.7e+37"
assert round(2 * 1.1015 / 0.05916, 2) == 37.24 and round(10**0.24, 1) == 1.7
LITRES = K_ZN / 6.02214076e23                                                # for one copper ion, with 1 mol/L of zinc
assert round(LITRES / 1e12) == 29                                            # km^3
assert f"{math.exp(2 * F * E_AG / RT):.1e}" == "3.5e+15" and round(2 * 0.1 / VOLT10, 2) == 3.38
assert round(-1000 * 0 + 10**3.38, -2) == 2400

KSP = math.exp(F * (E0["AgCl"] - E0["Ag"]) / RT)
assert f"{KSP:.1e}" == "1.8e-10" and round(0.222 - 0.799, 3) == -0.577 and round(-0.577 / 0.05916, 2) == -9.75
assert f"{10**-9.75:.1e}" == "1.8e-10" and f"{KSP**0.5:.1e}" == "1.3e-05" and round(KSP**0.5 * 143.32 * 1000, 1) == 1.9

# ---------------------------------------------------------------------------- a calorimeter against a voltmeter
_C = yaml.safe_load((Path(__file__).parents[2] / "thermo" / "codata.yaml").read_text(encoding="utf-8"))["species"]


def codata(name, key):
    """A value of the CODATA table and its uncertainty."""
    v = str(_C[name][key]).split("±") if name in _C else ["0", "0"]
    return float(v[0]), float(v[1]) if len(v) > 1 else 0.0


ROWS = (("Ag(cr)", 1), ("H+(aq)", 1), ("Cl-(aq)", 1), ("AgCl(cr)", -1), ("H2(g)", -0.5))
C_DH = sum(n * codata(s, "dfH")[0] for s, n in ROWS)
C_DS = sum(n * codata(s, "S")[0] for s, n in ROWS)
assert round(C_DH, 2) == -40.07 and round(C_DS, 2) == -62.44
C_DG = C_DH - 298.15 * C_DS / 1000
U_DG = math.hypot(*(n * codata(s, "dfH")[1] for s, n in ROWS), *(298.15 * n * codata(s, "S")[1] / 1000 for s, n in ROWS))
assert round(C_DG, 2) == -21.45 and round(-1000 * C_DG / F, 3) == 0.222 and round(U_DG, 2) == 0.15
assert round(1000 * 1000 * U_DG / F, 1) == 1.6                               # mV
