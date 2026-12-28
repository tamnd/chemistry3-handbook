"""Q2, Chapter 13, fig:aga-alanine-water. The two forms of alanine in the gas and in smooth water, as four steps. Data: data/Q2/alanine-in-water of Chapter 8."""
import csv
import os
from pathlib import Path

from _q2_13 import BAD, FULL, HYBRID, INK, ROOT, figure, lines, num, page

FOLDER = Path(os.environ["Q2_ALW"]) if "Q2_ALW" in os.environ else ROOT / "data" / "Q2" / "alanine-in-water" / "extract"
KJ = 2625.4996


def rows(name):
    with open(FOLDER / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


E = {(r["form"], r["shape_from"], r["run"]): KJ * float(r["energy_Eh"]) for r in rows("energies")}
WARM = {r["form"]: KJ * float(r["warm_1_bar_Eh"]) for r in rows("warm")}
N, Z = "neutral", "two charges"
ZERO = E[N, "gas", "gas"]
GAS = {N: 0.0, Z: E[Z, "water", "gas"] - ZERO}
WET = {N: E[N, "water", "water"] - ZERO, Z: E[Z, "water", "water"] - ZERO}
G = E[Z, "water", "water"] - E[N, "water", "water"] + WARM[Z] - WARM[N]
print("gas", {k: round(v, 1) for k, v in GAS.items()}, "water", {k: round(v, 1) for k, v in WET.items()}, "G in water", round(G, 1))


@figure("q2-13-alanine-in-water", size=(FULL, 3.0), kind="energy-profile", alt="TODO")
def chart(c):
    page(c, FULL, 3.0)
    top, low = max(GAS[Z], 0), min(WET.values())

    def y(e):
        return 0.95 + 5.3 * (e - low) / (top - low)

    for x, v, words in ((1.2, GAS, "in the gas"), (7.7, WET, "in smooth water")):
        lines(c, x + 1.6, 7.15, words)
        for form, col, words2 in ((N, INK, "without charges"), (Z, BAD, "with two charges")):
            c.segment((x, y(v[form])), (x + 3.2, y(v[form])), color=col, width=2.2)
            up = 0.27 if v[form] == max(v.values()) else -0.27
            lines(c, x + 1.6, y(v[form]) + up, f"{words2}, {num(v[form], 0)}", color=col, size="footnotesize")
    for form, col in ((N, INK), (Z, BAD)):
        c.segment((4.4, y(GAS[form])), (7.7, y(WET[form])), color=col, width=0.9, dash="dashed")
    lines(c, 11.15, (y(WET[N]) + y(WET[Z])) / 2 + 0.4, "with motion,", "298 K: " + f"{num(G, 0, sign=True)} kJ/mol", pos="right", color=HYBRID, size="footnotesize")
    lines(c, 0.1, 0.25, "energy in kJ/mol, counted from the best shape in the gas", pos="right", color="muted", size="footnotesize")
