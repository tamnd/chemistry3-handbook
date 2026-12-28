"""Q2, Chapter 12, fig:err-per-molecule. The error of the energy that takes a molecule apart, against the number of its atoms. Data: data/Q2/methods-15 and data/Q2/free-atoms."""
import csv
import math
import os
from pathlib import Path

from _q2_12 import FULL, HYBRID, SLOPE, computed, figure, frame, lines, page

ROOT = Path(os.environ.get("Q2_M12", Path(__file__).resolve().parents[2] / "data" / "Q2"))
KJ = 2625.4996


def rows(folder, name):
    p = ROOT / folder / "extract" / f"{name}.csv"
    with open(p if p.exists() else ROOT / folder / f"{name}.csv", newline="", encoding="utf-8") as h:
        return list(csv.DictReader(h))


E = {(r["method"], r["set"], r["molecule"]): KJ * float(r["energy_Eh"]) for r in rows("methods-15", "energies")}
E.update({(r["method"], r["set"], r["atom"]): KJ * float(r["energy_Eh"]) for r in rows("free-atoms", "energies")})
REF = {r["molecule"]: 4.184 * float(r["to_atoms_kcal_mol"]) for r in rows("methods-15", "reference")}
ATOMS = {}
for r in rows("methods-15", "shapes"):
    ATOMS.setdefault(r["molecule"], []).append(r["atom"])
assert set(ATOMS) == set(REF) and len(REF) == 18
SHOWN = (("PBE", "def2-tzvp", SLOPE), ("B3LYP", "def2-tzvp", HYBRID))
PAIRS = (("h2", "ch4"), ("ch4", "c2h6"), ("h2o", "methanol"), ("methanol", "ethanol"), ("h2co", "acetaldehyde"))      # one CH2 more
MISS = {(m, n): sum(E[m, b, a] for a in ATOMS[n]) - E[m, b, n] - REF[n] for m, b, _ in SHOWN for n in REF}
for m, b, _ in SHOWN:
    v = [MISS[m, n] for n in REF]
    print(m, "mean", round(sum(v) / 18, 1), "mean abs", round(sum(map(abs, v)) / 18, 1), "per atom", round(sum(MISS[m, n] / len(ATOMS[n]) for n in REF) / 18, 2), {n: round(MISS[m, n], 1) for n in REF})
    print("  one CH2 more:", [round(MISS[m, y] - MISS[m, x], 1) for x, y in PAIRS])


@figure("q2-12-error-per-molecule-or-atom", size=(FULL, 3.0), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.0)
    low, top = 20 * math.floor(min(0, *MISS.values()) / 20), 20 * math.ceil(max(MISS.values()) / 20)
    f = frame(c, (1.5, 9.6), (low, top), (1.6, 1.25, 11.2, 6.7))
    f.axes("", "", xticks=tuple(range(2, 10)), yticks=tuple(range(low, top + 1, 20 if top - low <= 120 else 40)), over=0)
    c.segment(f(1.5, 0), f(9.6, 0), color="muted", width=1.0)
    for m, _, col in SHOWN:
        for x, y in PAIRS:
            c.segment(f(len(ATOMS[x]), MISS[m, x]), f(len(ATOMS[y]), MISS[m, y]), color=col, width=0.8, dash="dashed")
        for n in REF:
            computed(c, f(len(ATOMS[n]), MISS[m, n]), col)
        lines(c, f(9.2, 0)[0] + 0.3, f(0, MISS[m, "ethanol"])[1], m, pos="right", color=col, size="footnotesize")
    lines(c, 6.4, 0.35, "atoms in the molecule", size="footnotesize")
    lines(c, 0.2, 7.25, "computed minus reference, kJ/mol", pos="right", size="footnotesize")
