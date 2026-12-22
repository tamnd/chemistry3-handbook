"""F4, Chapter 2, fig:sym-index. A part of an index of formulas, made from the set f4-names, and the way to aspirin in three steps."""

import csv
import re

from _f4_signs import COUNT, MARK, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def place(formula):
    """The key of Hill for a formula with carbon: C, H, and then the other symbols, each with its number."""
    a = ch.atoms_of(formula)
    return [(s, a[s]) for s in ["C", "H", *sorted(set(a) - {"C", "H"})] if s in a]


with open("data/F4/f4-names/extract/substances.csv", newline="", encoding="utf-8") as f:
    ROWS = sorted((place(r["formula"]), r["formula"], (r["everyday_name"] if r["everyday_name"] != "nan" else r["name"]).split(",")[0])
                  for r in csv.DictReader(f) if re.match(r"C(8|9|10)H\d", r["formula"]))
assert [r[1] for r in ROWS if ROWS and r[1].startswith("C9")] == ["C9H8O", "C9H8O4"] and len(ROWS) == 11


@figure("f4-02-hill-index", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A list of eleven substances sorted by formula: C8H8O3 vanillin, C8H9NO2 paracetamol, C8H10N4O2 caffeine, C8H18 isooctane, "
            "C9H8O cinnamaldehyde, C9H8O4 aspirin, C10H8 naphthalene, C10H14O two carvones, C10H16 limonene, C10H20O menthol. Three steps "
            "lead to aspirin: 9 carbons, 8 hydrogens, 4 oxygens.")
def hill_index(c):
    page(c, FULL, 2.45)
    y0, h = 5.85, 0.535
    for k, (_, f, name) in enumerate(ROWS):
        y = y0 - h * k
        if f == "C9H8O4":
            c.rounded_rect(4.6, y - 0.26, 12.3, y + 0.26, 0.08, fill=tint(MARK, 0.8), color=None)
        elif f.startswith("C9"):
            c.rounded_rect(4.6, y - 0.26, 12.3, y + 0.26, 0.08, fill=tint(MARK, 0.92), color=None)
        c.label((4.8, y), ch.tex(f), pos="right", gap=0)
        c.text((8.2, y), STRUT + name.replace("(", "$(").replace(")", ")$"), pos="right", gap=0)
    at = y0 - h * 5
    for x, tex, words, colour in ((0.65, r"\mathrm{C_9}", "first C", PLUS), (1.95, r"\mathrm{H_8}", "then H", COUNT), (3.25, r"\mathrm{O_4}", "the rest", MARK)):
        c.rounded_rect(x - 0.45, at - 0.36, x + 0.45, at + 0.36, 0.1, fill=tint(colour, 0.85), color=colour, width=1.2)
        c.label((x, at), tex, pos="center", color=colour)
        c.text((x, at - 0.68), STRUT + words, color=colour)
        c.arrow((x + 0.5, at), (x + 0.82, at), color="muted", width=1.4)
