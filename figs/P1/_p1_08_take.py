"""Shared by the figures of P1, Chapter 8, Section 8.4: the electron affinities.

Electron affinities in eV: NIST Chemistry WebBook (single values, read on 2026-12-22); H, Li and K from the table of Los
Alamos National Laboratory in the element pages of PubChem. 0 stands for an atom that forms no lasting negative ion.
"""

from _p1_08 import KJ

TAKES = {"H": 0.754, "He": 0, "Li": 0.618, "Be": 0, "B": 0.279743, "C": 1.262114, "N": 0, "O": 1.460982, "F": 3.401191,
         "Ne": 0, "Na": 0.5480, "Mg": 0, "Al": 0.433816, "Si": 1.389517, "P": 0.746609, "S": 2.077098, "Cl": 3.6127, "Ar": 0,
         "K": 0.501, "Ca": 0.024546}
assert [round(TAKES[s] * KJ, 1) for s in ("F", "Cl", "O")] == [328.2, 348.6, 141.0]
