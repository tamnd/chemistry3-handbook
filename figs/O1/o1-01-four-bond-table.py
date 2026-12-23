"""O1, Chapter 1, fig:car-table. The accounts of the data lab: four short chains, their bonds, and the heat that they give in air."""

import csv
from pathlib import Path

from _o1_01 import CENTRE, page

from chb.figlib import FULL, figure, table

with Path("data/O1/bond-energies-o1/extract/bonds.csv").open(encoding="utf-8") as f:
    E = {r["bond"]: int(r["kJ_per_mol"]) for r in csv.DictReader(f)}
CHAINS = (("C2H6", "ethane", {"C-C": 1, "C-H": 6, "O=O": 3.5}, {"C=O": 4, "O-H": 6}, 30.07, "lasts", r"$\mathrm{C{-}C}$"),
          ("Si2H6", "", {"Si-Si": 1, "Si-H": 6, "O=O": 3.5}, {"Si-O": 8, "O-H": 6}, 62.22, "can catch fire by itself", r"$\mathrm{Si{-}Si}$"),
          ("N2H4", "hydrazine", {"N-N": 1, "N-H": 4, "O=O": 1}, {"N#N": 1, "O-H": 4}, 32.05, "burns once it is lit", r"$\mathrm{N{-}N}$"),
          ("H2O2", "", {"O-O": 1, "O-H": 2}, {"O-H": 2, "O=O": 0.5}, 34.01, "falls apart slowly", r"$\mathrm{O{-}O}$"))
MATH = {"C2H6": r"$\mathrm{C_2H_6}$", "Si2H6": r"$\mathrm{Si_2H_6}$", "N2H4": r"$\mathrm{N_2H_4}$", "H2O2": r"$\mathrm{H_2O_2}$"}


def sums():
    out = []
    for name, _, broken, made, mass, *_ in CHAINS:
        a, b = (sum(E[k] * n for k, n in side.items()) for side in (broken, made))
        out.append((E[next(iter(broken))], a, b, b - a, (b - a) / mass))
    return out


assert [tuple(map(round, r[:4])) for r in sums()] == [(331, 4570, 5994, 1424), (199, 3880, 6506, 2626), (158, 2220, 2797, 577), (144, 1070, 1175, 105)]
assert [round(r[4], 1) for r in sums()] == [47.4, 42.2, 18.0, 3.1]


@figure("o1-01-four-bond-table", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="A table with four rows. Ethane: C-C 331, broken 4570, made 5994, heat 1424 kJ, 47.4 kJ for one gram, lasts. Si2H6: 199, 3880, 6506, 2626, 42.2, can catch fire by itself. "
            "Hydrazine: 158, 2220, 2797, 577, 18.0, burns once it is lit. H2O2: 144, 1070, 1175, 105, 3.1, falls apart slowly. The first and the last column of numbers fall from row to row.")
def bond_table(c):
    page(c, FULL, 1.5)
    rows, vals = [], sums()
    for (name, *_, words, _), r in zip(CHAINS, vals, strict=True):
        rows.append([MATH[name], *(str(round(v)) for v in r[:4]), f"{r[4]:.1f}", words])
    t = table.Table(c, rows, head=["", "chain bond", "broken", "made", "heat", "for 1 g", "in a bottle, in air"],
                    widths=[1.35, 1.95, 1.45, 1.45, 1.45, 1.45, 4.2], height=0.62, at=(0.08, 3.65))
    for col in (1, 4, 5):
        top = max(r[col - 1] for r in vals)
        for row, r in enumerate(vals):
            t.tint(row=row, col=col, color=CENTRE, k=0.95 - 0.45 * r[col - 1] / top)
    c.text((6.73, 0.25), r"\strut energies in kJ/mol, and for one gram in kJ/g", color="mutedtext")
