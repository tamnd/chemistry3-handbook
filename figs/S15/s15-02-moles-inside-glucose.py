"""S15, Chapter 2, fig:doz-moles-inside-glucose. What is in one molecule, a dozen and a mole of glucose."""

from _s15 import BUILDS, page, table

from chb.figlib import FULL, figure

PARTS = {"C": 6, "H": 12, "O": 6}
assert sum(PARTS.values()) == 24


@figure("s15-02-moles-inside-glucose", size=(FULL, 2.2), kind="drawing",
        alt="At the top the formula C6H12O6 with its small numbers in blue. Under it a table: one molecule has 6 atoms C, 12 atoms H and 6 atoms O. A dozen molecules have 72, 144 and 72. "
            "One mole of molecules has 6 mol, 12 mol and 6 mol.")
def inside(c):
    page(c, FULL, 2.2)
    x, y = 5.2, 4.75
    for e, n in PARTS.items():
        c.label((x, y), rf"\mathrm{{{e}}}", pos="right", gap=0, size="LARGE")
        c.label((x + 0.44, y - 0.2), str(n), pos="right", gap=0, color=BUILDS, size="large")
        x += 1.0 if n > 9 else 0.8
    cells = [[f"${f * n}{unit}$" for n in PARTS.values()] for f, unit in ((1, ""), (12, ""), (1, r"\ \mathrm{mol}"))]
    table(c, 0.05, 3.9, (4.9, 2.8, 2.8, 2.8), [("one molecule", *cells[0]), ("a dozen molecules", *cells[1]), ("one mole of molecules", *cells[2])],
          heads=("in", "C atoms", "H atoms", "O atoms"), high=0.98, head=0.7, colours=(None, None, BUILDS))
