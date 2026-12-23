"""E1, Chapter 4, fig:sun-mix. Two filters in one liquid: the absorbance adds up at each wavelength, and the gap closes."""

import csv

from _e1_04 import AVO, OCR, lines, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open("data/E1/uv-filters/extract/absorbance.csv", encoding="utf-8") as g:
    ROWS = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(g)]
WAVE = next(k for k in ROWS[0] if "wave" in k)
with open("data/E1/uv-filters/extract/peaks.csv", encoding="utf-8") as g:
    TOP = {r["filter"]: float(r["strength_L_mol_cm"]) / float(r["molar_mass_g_mol"]) / 1000 for r in csv.DictReader(g)}   # absorbance of 1 mg/L in 1 cm
assert round(TOP["octocrylene"], 4) == 0.0340 and round(TOP["avobenzone"], 3) == 0.110


def curve(name, mg):
    top = max(r[name] for r in ROWS if r[WAVE] >= 280)
    return [(r[WAVE], mg * TOP[name] * r[name] / top) for r in ROWS if r[WAVE] >= 280]


ONE, TWO = curve("octocrylene", 20), curve("avobenzone", 6)
BOTH = [(w, a + b) for (w, a), (_, b) in zip(ONE, TWO, strict=True)]
AT = {w: a for w, a in BOTH}
assert min(AT[w] for w in AT if 290 <= w <= 370) > 0.5


@figure("e1-04-mix-two-filters", size=(FULL, 2.6), kind="graph",
        alt="The absorbance of 20 milligrams of octocrylene and 6 milligrams of avobenzone in a litre, from 280 to 400 nm, and of both together. Octocrylene has nothing above 360 nm. The two together "
            "stay above 0.5 from 290 to 370 nm.")
def mix(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (280, 400), (0, 1.2), box=(1.1, 0.95, 9.4, 5.6))
    f.axes("", "", xticks=(280, 300, 320, 340, 360, 380, 400), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2))
    say(c, 5.2, 0.25, "wavelength in nm")
    say(c, 0.4, 6.15, "absorbance", pos="right")
    c.path([f(*q) for q in ONE], color=OCR, width=1.5, dash="dashed")
    c.path([f(*q) for q in TWO], color=AVO, width=1.5, dash="dashed")
    c.path([f(*q) for q in BOTH], color="ink", width=2.4)
    for y, colour, width, dash, words in ((5.1, "ink", 2.4, "solid", ("both together",)), (4.4, OCR, 1.5, "dashed", ("octocrylene,", "20 mg in a litre")), (3.3, AVO, 1.5, "dashed", ("avobenzone,", "6 mg in a litre"))):
        c.segment((9.75, y), (10.4, y), color=colour, width=width, dash=dash)
        lines(c, 10.55, y, words, pos="right")
