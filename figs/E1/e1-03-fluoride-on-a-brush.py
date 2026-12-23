"""E1, Chapter 3, fig:tee-brush. Milligrams of fluoride in a smear and in a pea, for two pastes."""

from _e1 import page, tint
from _e1_03 import FLUORIDE, STRUT

from chb.figlib import FULL, figure

ROWS = [(w, g, p, g * p / 1000) for w, g in (("smear, 0.04 g", 0.04), ("pea, 0.25 g", 0.25)) for p in (1000, 1450)]
assert [round(r[3], 3) for r in ROWS] == [0.04, 0.058, 0.25, 0.362]


@figure("e1-03-fluoride-on-a-brush", size=(FULL, 1.75), kind="graph",
        alt="Four bars. A smear has 0.04 milligrams of fluoride with 1000 ppm and 0.06 with 1450 ppm. A pea has 0.25 with 1000 ppm and 0.36 with 1450 ppm.")
def brush(c):
    page(c, FULL, 1.75)
    for i, (words, _, p, mg) in enumerate(ROWS):
        y = 3.75 - 0.8 * i - 0.35 * (i // 2)
        if i % 2 == 0:
            c.text((0.2, y - 0.4), STRUT + words, pos="right", gap=0)
        c.text((4.9, y), STRUT + f"{p} ppm", pos="left", gap=0, color="mutedtext")
        c.rounded_rect(5.1, y - 0.24, 5.1 + 17.5 * mg, y + 0.24, 0.04, color=FLUORIDE, width=0.9, fill=tint(FLUORIDE, 0.35 if p > 1000 else 0.7))
        c.text((5.1 + 17.5 * mg + 0.15, y), STRUT + f"{mg:.2f} mg", pos="right", gap=0)
