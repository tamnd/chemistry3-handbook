"""P6, Chapter 14, fig:top-where-from. The derivation of kT/h in four lines."""

from _p6_14 import FACTOR, FULL, page, rect, table, words

from chb.figlib import figure


@figure("p6-14-where-kt-over-h-comes-from", size=(FULL, 2.9), kind="drawing",
        alt="A table with four rows: the area of the strip, the states in it, the atoms on these states, and all layers together. The "
        "columns name what is counted, the formula, and what goes out: the length and the mass, nothing, nothing, the energy.")
def f(c):
    page(c, FULL, 2.9)
    rows4 = [("1", "area of the strip", "$v\\,t\\,\\mathrm{d}p = t\\,\\mathrm{d}\\varepsilon$", "mass, speed"),
             ("2", "states in it", "$t\\,\\mathrm{d}\\varepsilon/h$", "length of the box"),
             ("3", "atoms on them", "$p_0\\,\\mathrm{e}^{-\\varepsilon/(kT)}\\;t\\,\\mathrm{d}\\varepsilon/h$", ""),
             ("4", "all layers", "$p_0\\,t\\;kT/h$", "energy of the layer")]
    table(c, 0.4, 13.1, (6.7, 5.6, 4.4, 3.2, 2.0), (0.6, 1.5, 5.3, 9.6), ("", "you count", "formula", "goes out"), rows4)
    rect(c, 5.1, 1.55, 7.9, 2.45, color=FACTOR, width=1.5)
    words(c, 0.6, 0.75, "in one second and for one state that is always full: $kT/h$", pos="right", color=FACTOR)
