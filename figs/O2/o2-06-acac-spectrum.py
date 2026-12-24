"""O2, Chapter 6, fig:alp-spectrum. The proton spectrum of pentane-2,4-dione, from the places and heights in data/O2/acac-proton-spectrum."""

import csv
import os

from _o2 import page
from _o2_01 import say
from _o2_06 import ENOL_INK, KETO_INK, axis, trace

from chb.figlib import FULL, figure

H = 2.5
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/O2/acac-proton-spectrum/extract/tube-two-heights.csv")
with open(FILE, encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))


@figure("o2-06-acac-spectrum", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A spectrum with the larger shift on the left, from 16 to 0 ppm. The enol has blue lines: a low one at 15.3 for OH, one at 5.3 for CH and a tall one at 1.8 for two CH3 groups. The keto form has brown lines: a small one at 3.4 for CH2 and one at 2.0 for two CH3 groups.")
def spectrum(c):
    page(c, FULL, H)
    at = lambda v: 0.55 + (6.0 - v) * 1.45 + 3.85 if v <= 6.4 else 0.5 + (16.2 - v) * 1.45
    y, tall = 1.25, 4.6 / 95.7
    for form, ink in (("enol", ENOL_INK), ("keto", KETO_INK)):
        lines = [(float(r["shift_ppm"]), float(r["height"]) * tall) for r in ROWS if r["form"] == form and r["height"]]
        trace(c, at, y, lines, 0.012, 1.0, ink, 0.0, 6.3)
    trace(c, at, y, [(15.27, 0.45)], 0.09, 1.0, ENOL_INK, 14.05, 16.1)
    axis(c, at(16.15), at(14.0), y - 0.06, (16, 15, 14), at)
    axis(c, at(6.35), at(-0.1), y - 0.06, range(6, -1, -1), at)
    for x in (at(14.0) + 0.12, at(6.35) - 0.12):
        c.segment((x - 0.08, y - 0.24), (x + 0.08, y + 0.12), color="ink", width=0.8)
    say(c, (at(6.35) + at(0)) / 2, 0.3, "chemical shift in ppm", "mutedtext")
    say(c, at(15.27), y + 1.35, "OH", ENOL_INK)
    say(c, at(15.27), y + 0.9, "15.3", "mutedtext")
    for shift, words, ink, dx, side, up in ((5.32, "CH", ENOL_INK, 0, "center", 0.35), (3.40, "\\(\\mathrm{CH_2}\\)", KETO_INK, 0, "center", 0.35),
                                            (2.01, "\\(\\mathrm{CH_3}\\) twice", KETO_INK, -0.15, "left", 0.0), (1.82, "\\(\\mathrm{CH_3}\\) twice", ENOL_INK, 0.15, "right", -0.1)):
        h = next(float(r["height"]) for r in ROWS if float(r["shift_ppm"]) == shift) * tall
        say(c, at(shift) + dx, y + h + up, words, ink, side)
    say(c, 5.0, 5.9, r"\textbf{enol}", ENOL_INK, "right")
    say(c, 6.3, 5.9, r"\textbf{keto form}", KETO_INK, "right")
