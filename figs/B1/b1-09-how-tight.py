"""B1, Chapter 9, fig:inh-tight. The substrate and one guest of three enzymes on a scale of factors of ten."""

import math

from _b1 import page
from _b1_08 import dot, say
from _b1_09 import BRAKE, SUBSTRATE
from chb.figlib import FULL, figure

# name of the enzyme, K_M in mol/L, K_I in mol/L (or its smallest and largest value), name of the guest
ROWS = (("invertase", 16.7e-3, (58.8e-3,), "fructose"), ("triose phosphate isomerase", 0.25e-3, (0.055e-3,), "phosphoglycolate"), ("HMG-CoA reductase", 0.0137e-3, (2e-9, 250e-9), "statins"))
MARKS = ((-9, "1 nmol/L"), (-6, "1 µmol/L"), (-3, "1 mmol/L"))


@figure("b1-09-how-tight", size=(FULL, 2.8), kind="graph",
        alt="A scale of factors of ten from 1 nmol/L to 0.1 mol/L with three rows. Invertase: circle at 16.7 mmol/L, square for fructose at 58.8 mmol/L. Triose phosphate isomerase: circle at 0.25 mmol/L, square for phosphoglycolate at 0.055 mmol/L. "
            "HMG-CoA reductase: circle at 0.014 mmol/L, bar for statins from 2 to 250 nmol/L.")
def draw(c):
    page(c, FULL, 2.8)
    x0, x1, base, top = 1.0, 12.6, 1.5, 6.35

    def at(k):
        return x0 + (x1 - x0) * (math.log10(k) + 9) / 8
    for e in range(-9, 0):
        c.segment((at(10.0 ** e), base), (at(10.0 ** e), top), color="light", width=0.6)
    c.segment((x0, base), (x1, base), color="ink", width=1.0)
    for e, words in MARKS:
        c.segment((at(10.0 ** e), base), (at(10.0 ** e), base - 0.12), color="ink", width=1.0)
        say(c, (at(10.0 ** e), base - 0.1), words, "below", "ink", gap=3)
    say(c, ((x0 + x1) / 2 + 2.9, 0.4), r"holds loosely $\rightarrow$", "center", "mutedtext")
    say(c, (x0 + 1.4, 0.4), r"$\leftarrow$ holds firmly", "center", "mutedtext")
    for n, (name, km, ki, guest) in enumerate(ROWS):
        y = top - 0.85 - 1.55 * n
        say(c, (x0, y + 0.55), name, "right", "#0F6868", gap=0)
        c.segment((x0, y), (x1, y), color="muted", width=0.6)
        if len(ki) == 2:
            a, b = at(ki[0]), at(ki[1])
            c.polygon([(a, y - 0.13), (b, y - 0.13), (b, y + 0.13), (a, y + 0.13)], fill=BRAKE, color="white", width=0.5)
            middle = (a + b) / 2
        else:
            middle = at(ki[0])
            c.polygon([(middle - 0.13, y - 0.13), (middle + 0.13, y - 0.13), (middle + 0.13, y + 0.13), (middle - 0.13, y + 0.13)], fill=BRAKE, color="white", width=0.5)
        dot(c, (at(km), y), SUBSTRATE, 0.15)
        say(c, (middle, y - 0.13), guest, "below", BRAKE, gap=2)
        say(c, (at(km), y + 0.13), "substrate", "above", SUBSTRATE, gap=2)
