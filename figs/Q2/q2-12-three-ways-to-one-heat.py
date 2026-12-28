"""Q2, Chapter 12, fig:err-three-ways. The error of the energy of ethanol by three ways. Data: data/Q2/methods-15 and data/Q2/free-atoms."""
import csv
import os
from pathlib import Path

from _q2_12 import FULL, HF, HYBRID, INK, SLOPE, WAVE, bar, figure, lines, num, page

ROOT = Path(os.environ.get("Q2_M12", Path(__file__).resolve().parents[2] / "data" / "Q2"))
KJ = 2625.4996


def rows(folder, name):
    p = ROOT / folder / "extract" / f"{name}.csv"
    with open(p if p.exists() else ROOT / folder / f"{name}.csv", newline="", encoding="utf-8") as h:
        return list(csv.DictReader(h))


E = {(r["method"], r["set"], r["molecule"]): KJ * float(r["energy_Eh"]) for r in rows("methods-15", "energies")}
E.update({(r["method"], r["set"], r["atom"]): KJ * float(r["energy_Eh"]) for r in rows("free-atoms", "energies")})
REF = {r["molecule"]: -4.184 * float(r["to_atoms_kcal_mol"]) for r in rows("methods-15", "reference")}
WAYS = (("from the atoms", {"C": 2, "H": 6, "O": 1, "ethanol": -1}, 3394.2),
        ("from two gases", {"ethanol": 1, "h2o": 1, "co": -2, "h2": -4}, -363.1),
        ("with equal bonds", {"ethanol": 1, "ch4": 1, "methanol": -1, "c2h6": -1}, -21.3))
for name, n, want in WAYS:
    assert abs(sum(k * REF.get(m, 0) for m, k in n.items()) - want) < 0.06, name
SHOWN = (("HF", "def2-tzvp", "HF", HF), ("PBE", "def2-tzvp", "PBE", SLOPE), ("B3LYP", "def2-tzvp", "B3LYP", HYBRID), ("wB97X-V", "def2-tzvp", r"$\omega$B97X-V", HYBRID), ("MP2", "cc-pvtz", "MP2", WAVE), ("CCSD(T)", "cc-pvtz", "CCSD(T)", WAVE))
MISS = {(m, b): [sum(k * E[m, b, x] for x, k in n.items()) - want for _, n, want in WAYS] for m, b in dict.fromkeys(k[:2] for k in E)}
for k, v in MISS.items():
    print(*k, [round(x, 1) for x in v])


@figure("q2-12-three-ways-to-one-heat", size=(FULL, 3.1), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.1)
    big = max(abs(v) for m, b, _, _ in SHOWN for v in MISS[m, b])
    for j, (name, _, _) in enumerate(WAYS):
        x0 = 4.4 + 3.75 * j
        lines(c, x0, 7.35, name, size="footnotesize")
        c.segment((x0, 0.75), (x0, 6.9), color="muted", width=0.8)
        for i, (m, b, _, col) in enumerate(SHOWN):
            v = MISS[m, b][j]
            y = 6.35 - 1.0 * i
            w = 1.35 * v / big
            if abs(w) > 0.01:
                bar(c, min(x0, x0 + w), y - 0.24, max(x0, x0 + w), y + 0.24, col, k=0.5)
            lines(c, x0 + (0.12 if v < 0 else -0.12), y, num(v, 0, sign=round(v) != 0).replace("−0", "0") if abs(v) < 0.5 else num(v, 0, sign=True), pos="right" if v < 0 else "left", color=col, size="footnotesize")
    for i, (_, _, name, col) in enumerate(SHOWN):
        lines(c, 0.2, 6.35 - 1.0 * i, name, pos="right", color=col, size="footnotesize")
    lines(c, 0.2, 0.3, "computed minus reference, kJ/mol", pos="right", color=INK, size="footnotesize")
