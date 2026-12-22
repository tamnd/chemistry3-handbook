"""P2, Chapter 13, for exr:sea-draw-the-box. The box before the main reaction, and an empty one."""

import random

from _p2_13 import BICARB, CARB, GAS, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LOOK = {"CO2": GAS, "CO3^2-": CARB, "HCO3-": BICARB}
BEFORE = {"CO2": 2, "CO3^2-": 3, "HCO3-": 5}
AFTER = {"CO2": 0, "CO3^2-": 1, "HCO3-": 9}
CHARGE = {"CO2": 0, "CO3^2-": 2, "HCO3-": 1}
ch.conserved({"CO2": 1, "CO3^2-": 1, "H2O": 1}, {"HCO3-": 2})
for box in (BEFORE, AFTER):
    assert sum(n * CHARGE[s] for s, n in box.items()) == 11 and sum(box.values()) == 10


@figure("p2-13-problem-draw-the-box", size=(FULL, 1.8), kind="particles",
        alt="Left a box with two carbon dioxide molecules, three carbonate ions and five hydrogencarbonate ions. An arrow leads to an empty box.")
def problem_draw_the_box(c):
    kinds = [s for s, n in BEFORE.items() for _ in range(n)]
    random.Random(4).shuffle(kinds)
    for x0, words in ((0, "before"), (8.3, "after")):
        c.rounded_rect(x0, 0, x0 + 6.4, 3.0, 0.08, width=0.8)
        c.text((x0 + 3.2, 3.35), words, pos="center")
    for k, s in enumerate(kinds):
        p = (0.75 + 1.22 * (k % 5), 0.8 + 1.4 * (k // 5))
        c.circle(p, 0.54, n=40, color=LOOK[s], width=0.9, fill=tint(LOOK[s], 0.78))
        c.label(p, ch.tex(s), pos="center", size="tiny")
    c.arrow((6.65, 1.5), (8.05, 1.5), width=1.2)
