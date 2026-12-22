"""F3, Chapter 2, fig:usi-ppm-ladder. A sugar cube of 4 g in five amounts of water on a ruler of powers of ten. Moving: ppm-ladder."""

from math import log10

from _f3_02 import GOOD, POINT, tint

from chb.figlib import FULL, figure

# (what holds it, the mass of the water with the sugar in grams, how it is printed, the share as printed)
PLACES = (("mug", 400, "400 g", "1 percent"), ("pot", 4e3, "4 kg", "1 per mille"), ("bath", 160e3, "160 kg", "25 ppm"),
          ("tank", 4e6, "4 t", "1 ppm"), ("pool", 2500e6, "2500 t", "1.6 ppb"))
for (_, mass, _, words), (value, unit) in zip(PLACES, ((1, 1e-2), (1, 1e-3), (25, 1e-6), (1, 1e-6), (1.6, 1e-9)), strict=True):
    assert abs(4 / mass - value * unit) < 1e-12 and words.startswith(f"{value} ")
assert 50 * 25 * 2 == 2500                               # cubic metres of the pool, a tonne each
STEP = 2.15


@figure("f3-02-ppm-ladder", size=(FULL, 1.75), kind="graph",
        alt="A ruler from one hundredth at the left to one billionth at the right. Points stand on it for a sugar cube in a mug of 400 "
            "grams, 1 percent, in a pot of 4 kilograms, 1 per mille, in a bath of 160 kilograms, 25 ppm, in a tank of 4 tonnes, 1 ppm, "
            "and in a pool of 2500 tonnes, 1.6 ppb.")
def ppm_ladder(c):
    c.segment((-0.3, 0), (7 * STEP + 0.3, 0), width=0.9)
    for k in range(8):
        c.segment((k * STEP, 0), (k * STEP, -0.18), width=0.8)
        c.text((k * STEP, -0.55), f"$10^{{-{k + 2}}}$", pos="center", size="footnotesize")
    for name, mass, water, words in PLACES:
        x = STEP * (-log10(4 / mass) - 2)
        c.segment((x, 0), (x, 0.75), color=POINT, width=0.8)
        c.point((x, 0), color=POINT, r=2.6)
        c.rounded_rect(x - 0.98, 0.75, x + 0.98, 2.1, 0.12, color=GOOD, width=0.8, fill=tint(GOOD, 0.85))
        c.text((x, 1.75), name, pos="center", color=GOOD, size="footnotesize")
        c.text((x, 1.15), water, pos="center", size="footnotesize")
        c.text((x, 2.45), words, pos="center", color=POINT, size="footnotesize")
    c.text((7 * STEP / 2, -1.15), "mass fraction of the sugar", pos="center")
