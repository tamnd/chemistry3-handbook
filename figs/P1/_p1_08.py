"""Shared by the figures of P1, Chapter 8: the colours, the prices of the electrons, and the rules of Slater.

First ionization energies in eV: NIST Atomic Spectra Database, version 5.12, read on 2026-12-22. Each number that the
text of the chapter prints is checked here or in the program of its figure with an `assert`.
"""

import math

from chb.figlib import BACK, tint

PULL, PUSH = "#1D4ED8", "#B3471B"      # the pull of the nucleus, the push of the other electrons (as in Chapter 9)
LEFT = "#0F6868"                       # what is left of the pull
CLOUD = "#8FA3B0"                      # a shell of electrons
RYDBERG = 13.605693                    # eV, CODATA 2022
A0 = 52.917721                         # pm, the Bohr radius, CODATA 2022
KJ = 96.485332                         # kJ/mol for one electronvolt for each atom

ROW = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca").split()
FIRST = dict(zip(ROW, (13.598435, 24.587389, 5.391715, 9.322699, 8.298019, 11.260288, 14.53413, 13.618055, 17.42282,
                       21.564541, 5.139077, 7.646236, 5.985769, 8.15168, 10.486686, 10.360017, 12.967633, 15.759612,
                       4.340664, 6.113155)))
assert [round(FIRST[s] * KJ, 1) for s in ("Na", "K", "Be", "B", "N", "O")] == [495.8, 418.8, 899.5, 800.6, 1402.3, 1313.9]


def shells(electrons):
    """The shells of an atom or ion with up to 20 electrons: a list of (n, electrons in it)."""
    out = []
    for n, room in ((1, 2), (2, 8), (3, 8), (4, 2)):
        if electrons > 0:
            out.append((n, min(room, electrons)))
        electrons -= room
    return out


def slater(z, electrons=None):
    """What an outer electron keeps by the rules of Slater: (hidden by the inner shells, hidden by its own shell, left)."""
    *inner, (n, k) = shells(z if electrons is None else electrons)
    own = (k - 1) * (0.30 if n == 1 else 0.35)
    deep = sum(q * (0.85 if m == n - 1 else 1.0) for m, q in inner)
    return deep, own, z - deep - own


def road(symbol):
    """The effective charge from the price of the first electron, for an energy as in hydrogen."""
    n = shells(ROW.index(symbol) + 1)[-1][0]
    return n * math.sqrt(FIRST[symbol] / RYDBERG)


assert [f"{slater(z)[2]:.2f}" for z in (11, 12, 17, 19)] == ["2.20", "2.85", "6.10", "2.20"]
assert [f"{slater(z, 10)[2]:.2f}" for z in (9, 10, 11)] == ["4.85", "5.85", "6.85"]
assert [f"{road(s):.2f}" for s in ("Na", "K", "Cl", "He")] == ["1.84", "2.26", "2.93", "1.34"]


def cloud(c, x, y, r, k=0.8, layer=BACK, edge="muted"):
    """One shell of electrons as a pale disc."""
    c.circle((x, y), r, fill=tint(CLOUD, k), color=edge, width=0.5, layer=layer)


def nucleus(c, x, y, z, r=0.42):
    c.circle((x, y), r, fill=PUSH, color="none", width=0)
    c.label((x, y), f"{z}+", pos="center", color="white", size="footnotesize", tick=True)


def electron(c, x, y, r=0.16):
    c.circle((x, y), r, fill=PULL, color="none", width=0)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color="white", width=0.7)


# pm: covalent radii of Cordero and co-authors 2008 (10.1039/B801115J), read in the element pages of PubChem on 2026-12-22.
RADIUS = {"H": 31, "He": 28, "Li": 128, "Be": 96, "B": 84, "C": 76, "N": 71, "O": 66, "F": 57, "Ne": 58, "Na": 166, "Mg": 141,
          "Al": 121, "Si": 111, "P": 107, "S": 105, "Cl": 102, "Ar": 106, "K": 203, "Ca": 176, "Ga": 122, "Ge": 120, "As": 119,
          "Se": 120, "Br": 120, "Kr": 116, "Rb": 220, "In": 142}
# pm: ions, from the edges of crystals (NBS Circular 539, volumes I and II) with one agreement, 133 pm for F- (140 pm for O2-).
EDGE = {"NaF": 463.44, "KF": 534.7, "KCl": 629.31, "NaCl": 564.02, "MgO": 421.3}
ION = {"F": 133.0, "O": 140.0}
ION["Na"] = EDGE["NaF"] / 2 - ION["F"]
ION["K"] = EDGE["KF"] / 2 - ION["F"]
ION["Cl"] = EDGE["KCl"] / 2 - ION["K"]
ION["Mg"] = EDGE["MgO"] / 2 - ION["O"]
assert {s: round(r) for s, r in ION.items()} == {"F": 133, "O": 140, "Na": 99, "K": 134, "Cl": 180, "Mg": 71}
assert round(ION["Na"] + ION["Cl"]) == 279 and round(EDGE["NaCl"] / 2) == 282
METAL = {"Na": 186, "K": 227}          # pm: half the distance of neighbours in the metal, element pages of PubChem
