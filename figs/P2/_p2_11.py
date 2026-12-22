"""Shared by the figures of P2, Chapter 11: the colours of the chapter, its signs, and the numbers of the text.

An electron is a teal dot in each figure, copper is brown, zinc is grey, and the blue is the copper ion in water. Each
number that the text gives is checked here with an `assert`.
"""

import math

from chb.figlib import BACK, MARK, tint
from chb.figlib import elements as el

COPPER = el.colour("Cu")
ZINC = "#8895A1"         # darker than the ball of a zinc atom, so that a plate reads as metal beside white paper
BLUE = "#1F6FB8"         # copper ions in water
ELECTRON = "#0F6868"     # electrons, and nothing else

F = 96485.33212          # C/mol
E_CHARGE = 1.602176634e-19

# ---------------------------------------------------------------------------- section 1: the blue that fades
N_CU = 0.0500 * 0.100    # mol of copper ions in 50.0 mL with 0.100 mol/L
M_ZN, M_CU = 65.38, 63.546
assert round(N_CU * M_ZN, 3) == 0.327 and round(N_CU * M_CU, 3) == 0.318
assert round(N_CU * (M_ZN - M_CU) * 1000, 1) == 9.2                    # mg
assert round(2 * N_CU * 6.02214076e23 / 1e21, 2) == 6.02 and round(2 * N_CU * F) == 965

# ---------------------------------------------------------------------------- section 1: the charges of water
DIPOLE = 1.855 * 0.20819434                                            # e angstrom, from debye (Shostak 1991)
R_OH, ANGLE = 0.958, 104.48                                            # angstrom, degrees (Hoy and Bunker 1979)
Q_H = DIPOLE / (2 * R_OH * math.cos(math.radians(ANGLE / 2)))          # e, if each charge sits on a nucleus
assert round(DIPOLE, 3) == 0.386 and round(Q_H, 2) == 0.33


def electron(c, p, r=0.13, **kw):
    """One electron: a teal dot with its minus sign."""
    c.circle(p, r, color=ELECTRON, width=0.4, fill=ELECTRON, layer=kw.pop("layer", MARK))
    c.segment((p[0] - 0.55 * r, p[1]), (p[0] + 0.55 * r, p[1]), color="white", width=0.7, layer=MARK)


def liquid(c, x0, y0, x1, y1, colour=BLUE, k=0.6):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
    c.segment((x0, y1), (x1, y1), color="muted", width=0.5)


def glass(c, x0, y0, x1, y1, lip=0.12):
    """The wall of a beaker, seen from the side."""
    c.path([(x0 - lip, y1 + lip), (x0, y1 - lip), (x0, y0), (x1, y0), (x1, y1 - lip), (x1 + lip, y1 + lip)], width=1.1)


def plate(c, x0, y0, x1, y1, colour, k=0.0, **kw):
    """A strip of metal."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=kw.pop("width", 0.6),
           fill=tint(colour, k) if k else colour, **kw)


# ---------------------------------------------------------------------------- whose electrons are they?
PAULING = {"H": 2.20, "C": 2.55, "N": 3.04, "O": 3.44, "F": 3.98, "Cl": 3.16}      # pubchem2026, table of the elements
OUTER = {"H": 1, "C": 4, "N": 5, "O": 6, "F": 7, "Cl": 7}                    # outer electrons of a free atom


def shares(mol):
    """For a molecule of a record with its hydrogens: the electrons that each atom owns when each shared pair goes to
    the atom with the larger electronegativity (one each between equal atoms), and the oxidation numbers."""
    own = [mol.nonbonding(n + 1) for n in range(len(mol.atoms))]
    for b in mol.bonds:
        x, y = (PAULING[mol.atoms[i].symbol] for i in (b.a, b.b))
        own[b.a] += b.order * (2 if x > y else 1 if x == y else 0)
        own[b.b] += b.order * (2 if y > x else 1 if x == y else 0)
    numbers = [OUTER[a.symbol] - n for a, n in zip(mol.atoms, own, strict=True)]
    assert sum(numbers) == mol.charge
    return own, numbers


def signed(n):
    """An oxidation number: the sign first, with a true minus."""
    return "0" if n == 0 else f"{'+' if n > 0 else '−'}{abs(n)}"
