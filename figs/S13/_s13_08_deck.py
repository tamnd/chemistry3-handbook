"""The thirty cards of lab:men-thirty-cards, S13, Chapter 8: the main groups of the rows 2 to 6 without three cards. Mass and density come
from the card set of the volume, and the look is short for the description on the page of the element in PubChem. Run this file to
print the table of the lab."""

import random
from decimal import ROUND_HALF_UP, Decimal
from types import SimpleNamespace

from _s13_cards import card

ROWS = ["Li Be B C N O F", "Na Mg Al Si P S Cl", "K Ca Ga Ge As Se Br", "Rb Sr In Sn Sb Te I", "Cs Ba Tl Pb Bi"]
MISSING = ("Mg", "Rb", "Sb")
LOOK = {"Li": "soft silvery metal", "Be": "silver-white metal", "B": "black-brown powder", "C": "soft black solid", "N": "colourless gas",
        "O": "colourless gas", "F": "pale yellow-green gas", "Na": "soft silvery metal", "Al": "silver-white metal", "Si": "blue-grey, shines",
        "P": "white waxy solid", "S": "pale yellow crystals", "Cl": "yellow-green gas", "K": "soft silvery metal", "Ca": "silver-white metal",
        "Ga": "soft silvery metal", "Ge": "brittle, silver-white", "As": "brittle, silver-grey", "Se": "silvery or red powder", "Br": "deep red liquid",
        "Sr": "soft silvery metal", "In": "silver-grey metal", "Sn": "soft silvery metal", "Te": "brittle, silver-white", "I": "blue-black, shines",
        "Cs": "soft pale-gold metal", "Ba": "soft silvery metal", "Tl": "soft silvery metal", "Pb": "soft grey metal", "Bi": "silver-pink metal"}
HIGHEST = ["E2O", "EO", "E2O3", "EO2", "E2O5", "EO3", "E2O7"]
NO_OXIDE = {"O", "F", "Br", "I", "Bi"}
SIMPLE = ["ECl", "ECl2", "ECl3", "ECl4", "ECl3", "ECl2", "ECl"]

PLACE = {s: (r, k) for r, row in enumerate(ROWS) for k, s in enumerate(row.split())}
_order = [s for s in PLACE if s not in MISSING]
random.Random(1871).shuffle(_order)


def _density(g):
    value, step = (g.gas_density / 1000, "0.0001") if g.gas_density else (g.density, "0.1" if g.density >= 10 else "0.01")
    return str(Decimal(str(value)).quantize(Decimal(step), ROUND_HALF_UP))


DECK = {}
for _n, _s in enumerate(_order, 1):
    _g, (_r, _k) = card(_s), PLACE[_s]
    DECK[_s] = SimpleNamespace(number=_n, symbol=_s, mass=f"{_g.mass:.2f}", density=_density(_g), look=LOOK[_s], family=_k + 1, row=_r,
                               oxide="" if _s in NO_OXIDE else HIGHEST[_k], chloride="ECl4" if _s in ("Se", "Te") else SIMPLE[_k])
assert len(DECK) == 30

__all__ = ["DECK", "HIGHEST", "MISSING", "PLACE", "ROWS"]

if __name__ == "__main__":
    for d in DECK.values():
        print(f"| {d.number} | {d.mass} | {d.look} | {d.density} | " + (rf"$\ce{{{d.oxide}}}$" if d.oxide else "none") + rf" | $\ce{{{d.chloride}}}$ |")
    for d in DECK.values():
        print(d.number, d.symbol, end="; ")
