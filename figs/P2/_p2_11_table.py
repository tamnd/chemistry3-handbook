"""Standard potentials for P2, Chapter 11, computed from the Gibbs energies of formation of NBS Technical Note 270.

A half-reaction is written as it takes electrons: `left + z e- -> right`. Its standard potential is
E = -(G(right) - G(left)) / (z F), with the value zero for H+, H2 and the electron. The numbers of the text of
Sections 11.4 to 11.6 are checked here with asserts.
"""

import math
from pathlib import Path

import yaml

F = 96485.33212                                                              # C/mol
RT = 8.314462618 * 298.15                                                    # J/mol
_NBS = yaml.safe_load((Path(__file__).parents[2] / "thermo" / "nbs270.yaml").read_text(encoding="utf-8"))["species"]


def gibbs(side):
    """The sum of the Gibbs energies of formation of {species: coefficient}, in kJ/mol."""
    return sum(n * _NBS[s]["dfG"] for s, n in side.items())


# key: electrons, what takes them, what it becomes, the couple for a label
HALVES = {
    "F2": (2, {"F2(g)": 1}, {"F-(aq)": 2}, "F2", "F-"),
    "H2O2": (2, {"H2O2(aq)": 1, "H+(aq)": 2}, {"H2O(l)": 2}, "H2O2", "H2O"),
    "PbO2": (2, {"PbO2(cr)": 1, "H+(aq)": 4, "SO4^2-(aq)": 1}, {"PbSO4(cr)": 1, "H2O(l)": 2}, "PbO2", "PbSO4"),
    "MnO4": (5, {"MnO4-(aq)": 1, "H+(aq)": 8}, {"Mn^2+(aq)": 1, "H2O(l)": 4}, "MnO4-", "Mn^2+"),
    "Cl2": (2, {"Cl2(g)": 1}, {"Cl-(aq)": 2}, "Cl2", "Cl-"),
    "O2": (4, {"O2(g)": 1, "H+(aq)": 4}, {"H2O(l)": 2}, "O2", "H2O"),
    "Br2": (2, {"Br2(l)": 1}, {"Br-(aq)": 2}, "Br2", "Br-"),
    "Ag": (1, {"Ag+(aq)": 1}, {"Ag(cr)": 1}, "Ag+", "Ag"),
    "Fe3": (1, {"Fe^3+(aq)": 1}, {"Fe^2+(aq)": 1}, "Fe^3+", "Fe^2+"),
    "O2p": (2, {"O2(g)": 1, "H+(aq)": 2}, {"H2O2(aq)": 1}, "O2", "H2O2"),
    "I2": (2, {"I2(cr)": 1}, {"I-(aq)": 2}, "I2", "I-"),
    "Cu": (2, {"Cu^2+(aq)": 1}, {"Cu(cr)": 1}, "Cu^2+", "Cu"),
    "AgCl": (1, {"AgCl(cr)": 1}, {"Ag(cr)": 1, "Cl-(aq)": 1}, "AgCl", "Ag"),
    "H": (2, {"H+(aq)": 2}, {"H2(g)": 1}, "H+", "H2"),
    "Pb": (2, {"Pb^2+(aq)": 1}, {"Pb(cr)": 1}, "Pb^2+", "Pb"),
    "Fe": (2, {"Fe^2+(aq)": 1}, {"Fe(cr)": 1}, "Fe^2+", "Fe"),
    "Zn": (2, {"Zn^2+(aq)": 1}, {"Zn(cr)": 1}, "Zn^2+", "Zn"),
    "Al": (3, {"Al^3+(aq)": 1}, {"Al(cr)": 1}, "Al^3+", "Al"),
    "Mg": (2, {"Mg^2+(aq)": 1}, {"Mg(cr)": 1}, "Mg^2+", "Mg"),
    "Na": (1, {"Na+(aq)": 1}, {"Na(cr)": 1}, "Na+", "Na"),
}
E0 = {k: -1000 * (gibbs(right) - gibbs(left)) / (z * F) for k, (z, left, right, _, _) in HALVES.items()}
assert len(E0) == 20 and list(E0.values()) == sorted(E0.values(), reverse=True)

# ------------------------------------------------------------------------------- section 4: the numbers of the text
PRINTED = {"F2": 2.889, "H2O2": 1.763, "PbO2": 1.687, "MnO4": 1.512, "Cl2": 1.360, "O2": 1.229, "Br2": 1.077,
           "Ag": 0.799, "Fe3": 0.769, "O2p": 0.695, "I2": 0.534, "Cu": 0.339, "AgCl": 0.222, "H": 0.0, "Pb": -0.127,
           "Fe": -0.409, "Zn": -0.762, "Al": -1.676, "Mg": -2.357, "Na": -2.715}
for _k, _v in PRINTED.items():
    assert abs(E0[_k] - _v) < 0.000501, (_k, E0[_k])
assert round(E0["Cu"] - E0["Zn"], 3) == 1.101 and round(E0["Ag"] - E0["Cu"], 3) == 0.460
assert round(E0["Ag"] - E0["Zn"], 3) == 1.561 and round(E0["H2O2"] - E0["O2p"], 3) == 1.069       # 1.0686

assert math.isclose(RT, 2478.957, abs_tol=0.001)
