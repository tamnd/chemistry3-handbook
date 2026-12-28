"""Q2, Chapter 13, fig:aga-last-page. The first sheet that a reader of the study sees. The numbers are read from the two folders of alanine."""
import csv
import math
import os
from pathlib import Path

from _q2_13 import BAD, FORCE, FULL, GOOD, HYBRID, INK, ROOT, SHAPES, above, family, figure, file, gibbs, lines, num, page, shares, study_shares

FOLDER = Path(os.environ["Q2_ALW"]) if "Q2_ALW" in os.environ else ROOT / "data" / "Q2" / "alanine-in-water" / "extract"


def rows(name):
    with open(FOLDER / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


KJ = 2625.4996
E = {(r["form"], r["shape_from"], r["run"]): KJ * float(r["energy_Eh"]) for r in rows("energies")}
WARM = {r["form"]: KJ * float(r["warm_1_bar_Eh"]) for r in rows("warm")}
WATER = E["two charges", "water", "water"] - E["neutral", "water", "water"] + WARM["two charges"] - WARM["neutral"]
ONE = [100 * v["I"] for v in (*(shares((family(n), e) for n, e in gibbs(k).items()) for k in ("B3LYP_D4_def2_TZVP_Eh", "MP2_def2_TZVP_Eh")), study_shares())]
HYB, BEST = above("B3LYP_D4_def2_TZVP_Eh"), above("MP2_def2_TZVP_Eh")
D = [HYB[n] - BEST[n] for n, _, _ in SHAPES[1:]]
M = sum(D) / 8
BAR = 2.365 * math.sqrt(sum((d - M) ** 2 for d in D) / 7) * math.sqrt(1 + 1 / 8)
print("share of I", [round(x) for x in ONE], "bar", round(BAR, 1), "water", round(WATER, 1))
ROWS = (("Question", INK, ("Which shape does alanine have in the gas at 298 K? And in water?",)),
        ("Answer", GOOD, (f"Gas: no single shape. Shape I has {num(min(ONE), 0)} to {num(max(ONE), 0)} of 100, by three lists.",
                          f"Water: two charges, {num(abs(WATER), 0)} kJ/mol {'below' if WATER < 0 else 'above'} the form without charges.")),
        ("Bar", HYBRID, (f"± {num(BAR, 1)} kJ/mol for a shape in the gas, against a better calculation.",)),
        ("Methods", HYBRID, ("B3LYP-D4 and MP2, def2-TZVP; motion by GFN2-xTB; water by SMD.",)),
        ("Files", FORCE, ("alanine-shapes and alanine-in-water; each has one command and its sums.",)),
        ("Not said", BAD, ("The gas of the experiment was cold. The water here has no molecules.", "No energy was measured. The list of shapes may have a hole.")))


@figure("q2-13-last-page-of-the-study", size=(FULL, 2.65), kind="drawing", alt="TODO")
def chart(c):
    page(c, FULL, 2.65)
    file(c, 0.1, 0.1, 13.35, 6.6, color=INK)
    y = 6.1
    for k, (head, col, words) in enumerate(ROWS):
        if k:
            c.segment((0.35, y + 0.42), (13.1, y + 0.42), color="light", width=0.7)
        lines(c, 0.4, y, head, pos="right", color=col, size="footnotesize")
        lines(c, 2.35, y, *words, pos="right", size="footnotesize", step=0.45)
        y -= 0.45 * (len(words) - 1) + 0.92
