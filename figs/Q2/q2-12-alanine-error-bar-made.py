"""Q2, Chapter 12, fig:err-alanine. How the bar of the study of alanine comes about: eight differences between two methods, their mean, and the interval for the next one."""
import csv
import os
from pathlib import Path

from _q2_12 import FULL, HYBRID, WAVE, bar, computed, figure, frame, lines, math, me, num, page

ROOT = Path(__file__).resolve().parents[2]
FOLDER = Path(os.environ.get("Q2_ALA", ROOT / "data" / "Q2" / "alanine-shapes" / "extract"))
HARTREE = 2625.4996
SHAPES = (("2", "IIa"), ("1", "II"), ("3", "III"), ("8", "I′"), ("7", "III′ (1)"), ("5", "III′ (2)"), ("10", "far (1)"), ("9", "far (2)"))
with open(FOLDER / "energies.csv", newline="", encoding="utf-8") as h:
    E = {r["shape"]: [HARTREE * float(r[k]) for k in ("B3LYP_D4_def2_TZVP_Eh", "MP2_def2_TZVP_Eh")] for r in csv.DictReader(h)}
UP = {n: [a - b for a, b in zip(E[n], E["4"])] for n, _ in SHAPES}
GAP = [UP[n][0] - UP[n][1] for n, _ in SHAPES]
MEAN = me(GAP)
S = math.sqrt(sum((d - MEAN) ** 2 for d in GAP) / 7)
BAR = 2.365 * S * math.sqrt(1 + 1 / 8)
for (n, name), d in zip(SHAPES, GAP):
    print(name, [round(v, 1) for v in UP[n]], round(d, 1))
print("mean", round(MEAN, 2), "s", round(S, 2), "bar", round(BAR, 2))


@figure("q2-12-alanine-error-bar-made", size=(FULL, 3.1), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.1)
    low, top = math.floor(min(MEAN - BAR, *GAP)) - 1, math.ceil(max(MEAN + BAR, *GAP)) + 1
    f = frame(c, (low, top), (0, 8.6), (7.2, 1.35, 13.2, 6.75))
    bar(c, f(MEAN - BAR, 0)[0], f(0, 0)[1], f(MEAN + BAR, 0)[0], f(0, 8.6)[1], HYBRID, k=0.88, width=0)
    f.axes("", "", xticks=tuple(range(low, top + 1)), yticks=(), over=0)
    c.segment(f(MEAN, 0), f(MEAN, 8.6), color=HYBRID, width=1.2)
    c.segment(f(0, 0), f(0, 8.6), color="muted", width=0.7, dash="dashed")
    for x, words, col in ((1.0, "shape", "muted"), (3.35, "B3LYP-D4", HYBRID), (5.4, "MP2", WAVE)):
        lines(c, x, 7.35, words, color=col, size="footnotesize")
    lines(c, 10.2, 7.35, "B3LYP-D4 minus MP2, kJ/mol", size="footnotesize")
    for i, ((n, name), d) in enumerate(zip(SHAPES, GAP)):
        y = f(0, 8 - i)[1]
        lines(c, 1.0, y, name, size="footnotesize")
        lines(c, 3.35, y, num(UP[n][0], 1), color=HYBRID, size="footnotesize")
        lines(c, 5.4, y, num(UP[n][1], 1), color=WAVE, size="footnotesize")
        computed(c, (f(d, 0)[0], y), HYBRID)
    lines(c, 10.2, 0.35, f"next one: {num(MEAN, 1, sign=True)} ± {num(BAR, 1)}", color=HYBRID, size="footnotesize")
    lines(c, 0.2, 0.35, "energy above shape I, kJ/mol", pos="right", color="muted", size="footnotesize")
