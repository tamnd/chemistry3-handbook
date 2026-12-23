"""S15, Chapter 3, fig:tbl-problem-labels. Four jars with one number on each label."""

from _s15 import STRUT, page
from _s15_03 import jar

from chb.figlib import FULL, figure

JARS = (("salt", "NaCl", "#9CA3AF", 0.62), ("water", "H_2O", "#0369A1", 0.5), ("copper", "Cu", "#B45309", 0.2), ("baking soda", "NaHCO_3", "#9CA3AF", 0.3))
GIVEN = {"salt": (r"29.2\ \mathrm{g}",), "water": (r"2.00\ \mathrm{mol}",), "copper": (r"3.01 \times 10^{23}", "atoms"),
         "baking soda": (r"8.40\ \mathrm{g}",)}


@figure("s15-03-problem-labels", size=(FULL, 2.05), kind="drawing",
        alt="Four jars. The label of the salt jar says 29.2 g, the label of the water jar 2.00 mol, the label of the copper jar 3.01 times ten to the 23 atoms, the label of the baking soda jar 8.40 g.")
def f(c):
    page(c, FULL, 2.05)
    for x, (name, formula, colour, level) in zip((1.8, 5.1, 8.4, 11.7), JARS, strict=True):
        jar(c, x, 0.35, 2.75, 3.9, colour, level)
        c.rounded_rect(x - 1.25, 1.35, x + 1.25, 3.7, 0.06, width=0.8, fill="white")
        c.text((x, 3.35), STRUT + name)
        c.label((x, 2.85), rf"\mathrm{{{formula}}}", pos="center")
        c.segment((x - 1.1, 2.5), (x + 1.1, 2.5), color="muted", width=0.6)
        c.label((x, 2.1), GIVEN[name][0], pos="center")
        if len(GIVEN[name]) > 1:
            c.text((x, 1.65), GIVEN[name][1])
