"""P1, Chapter 9, fig:bon-lab-two-scales. Fifteen elements on two scales of electronegativity, and the lines that cross."""

import csv

from _p1_09 import DATA, METAL

from chb.figlib import FULL, figure

ROWS = {r["symbol"]: (float(r["chi_batsanov"]), float(r["chi_tantardini_oganov"]))
        for r in csv.DictReader((DATA / "triangle-30" / "extract" / "elements.csv").open(encoding="utf-8"))}
METALS = ("Cs", "Na", "Mg", "Fe", "Cu", "Al", "Zn", "Au", "Ga")
OTHERS = ("Si", "As", "C", "S", "O", "F")
WIDTH, HEIGHT = 11.0, 3.0


def place(symbol, scale):
    """From 0 for caesium to the full width for fluorine."""
    low, high = ROWS["Cs"][scale], ROWS["F"][scale]
    return WIDTH * (ROWS[symbol][scale] - low) / (high - low)


# Copper goes over silicon and gold, and zinc falls below iron.
assert place("Cu", 0) < place("Au", 0) < place("Si", 0) and place("Cu", 1) > place("Si", 1) > place("Au", 1)
assert place("Zn", 0) > place("Fe", 0) and place("Zn", 1) < place("Fe", 1)
# The names over one place or between two, with a small move to the side where names would touch.
TOP = ((("Cs",), 0), (("Na",), 0), (("Mg", "Fe"), -0.25), (("Cu",), -0.08), (("Al", "Zn"), 0), (("Au", "Ga"), 0.32), (("Si",), 0.35), (("As",), 0), (("C",), 0),
       (("S",), 0), (("O",), 0), (("F",), 0))
LOW = ((("Cs",), 0), (("Na",), -0.12), (("Zn", "Fe"), -0.18), (("Mg", "Ga"), 0.15), (("Al",), 0.3), (("Au",), -0.42), (("Si",), -0.02), (("Cu",), 0.25), (("As", "C"), 0),
       (("S",), 0), (("O",), 0), (("F",), 0))


@figure("p1-09-lab-two-scales", size=(FULL, 2.3), kind="graph",
        alt="Two level lines, one above the other, each from caesium to fluorine. The upper one is scale B, the lower one "
            "scale T. A line joins the two places of each of fifteen elements. The line of copper crosses those of aluminium, "
            "gold, gallium and silicon. The line of zinc goes the other way and crosses those of iron and magnesium, and the "
            "line of gallium crosses that of aluminium. The lines of the nonmetals hardly cross.")
def two_scales(c):
    c.view(-1.1, WIDTH + 0.6, -0.75, HEIGHT + 0.75)
    for y, name in ((HEIGHT, "B"), (0, "T")):
        c.path([(0, y), (WIDTH, y)], width=1.0)
        c.text((-0.55, y), name, pos="left", gap=2)
    for s in METALS + OTHERS:
        metal = s in METALS
        c.path([(place(s, 0), HEIGHT), (place(s, 1), 0)], color=METAL if metal else "ink", width=1.8 if metal else 0.8)
        for scale, y in ((0, HEIGHT), (1, 0)):
            c.point((place(s, scale), y), r=1.9, color=METAL if metal else "ink")
    for names, scale, y, side in ((TOP, 0, HEIGHT, "above"), (LOW, 1, 0, "below")):
        for group, move in names:
            x = sum(place(s, scale) for s in group) / len(group)
            c.text((x + move, y), ", ".join(group), pos=side, gap=5, size="footnotesize", color=METAL if set(group) <= set(METALS) else "ink")
