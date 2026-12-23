"""Shared by the tables of S13, Chapter 8: which element is a metal, a non-metal or between, and which ones nobody has seen."""

from _s13 import BETWEEN, METAL, NONMETAL

from chb.figlib import elements, style

Z = {s: elements.element(s).number for s in elements.SYMBOLS}
AIR = {"He", "Ne", "Ar", "Kr", "Xe", "Rn"}
NON = {"C", "N", "O", "F", "P", "S", "Cl", "Se", "Br", "I"} | AIR
MID = {"B", "Si", "Ge", "As", "Sb", "Te"}
UNSEEN = {s for s, z in Z.items() if z in (85, 87) or z >= 100}
assert len(UNSEEN) == 21
HYDROGEN = "#1D4ED8"
CLASSES = {s: HYDROGEN if s == "H" else NONMETAL if s in NON else BETWEEN if s in MID else METAL for s in Z if s not in UNSEEN}
METALS = sum(1 for v in CLASSES.values() if v == METAL)
assert METALS == 118 - 21 - 6 - 16 - 1 == 74


def pale(colour, k=0.72):
    return "#" + style.tint(colour, k)


PALE = {s: pale(v) for s, v in CLASSES.items()}

__all__ = ["AIR", "CLASSES", "HYDROGEN", "MID", "NON", "PALE", "UNSEEN", "Z", "pale"]
