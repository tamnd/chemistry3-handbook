"""F7, Chapter 8, fig:wig-stretch-table. The bonds that stay in five molecules, and the rows of the stretches."""

from _f7 import group, page
from _f7_08 import AMMONIA, METHANE, SIXFOLD, SQUARE, STRETCH, WATER, fall, formula, rows, stay_on, whole

from chb.figlib import FULL, figure

ONES = (("H2O", "C2v", WATER), ("NH3", "C3v", AMMONIA), ("CH4", "Td", METHANE), ("XeF4", "D4h", SQUARE), ("SF6", "Oh", SIXFOLD))


@figure("f7-08-stretches-counted", size=(FULL, 2.2), kind="drawing",
        alt="A table with five molecules. Water in C2v: 2, 0, 0, 2 bonds stay, rows A1 and B2. Ammonia in C3v: 3, 0, 1, rows A1 and E. Methane in Td: 4, 1, 0, 0, 2, rows A1 and T2. Xenon tetrafluoride in D4h: 4, 0, 0, 2, 0, 0, 0, 4, 2, 0, rows A1g, B1g and Eu. Sulfur hexafluoride in Oh: 6, 0, 0, 2, 2, 0, 0, 2, 0, 4, rows A1g, Eg and T1u.")
def counted_bonds(c):
    page(c, FULL, 2.2)
    for x, words in ((0.4, "molecule"), (2.25, "group"), (3.8, "bonds that stay, class by class"), (10.2, "rows")):
        c.text((x, 5.1), words, pos="right", gap=0, size="small", color="mutedtext")
    for y in (4.78, 0.4):
        c.segment((0.3, y), (13.15, y), width=0.9)
    want = ({"A1": 1, "B2": 1}, {"A1": 1, "E": 1}, {"A1": 1, "T2": 1}, {"A1g": 1, "B1g": 1, "Eu": 1}, {"A1g": 1, "Eg": 1, "T1u": 1})
    for k, (f, g, places) in enumerate(ONES):
        y = 4.35 - 0.85 * k
        n = stay_on(g, places[1:])
        assert fall(g, n) == want[k]
        c.label((0.4, y), formula(f), pos="right", gap=0)
        c.label((2.25, y), group(g), pos="right", gap=0)
        for j, v in enumerate(n):
            c.label((4.0 + 0.58 * j, y), whole(v), pos="center", color=STRETCH if v > 0.5 else "mutedtext")
        c.label((10.2, y), rows(fall(g, n)), pos="right", gap=0)
