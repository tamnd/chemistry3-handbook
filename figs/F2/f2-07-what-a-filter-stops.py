"""F2, Chapter 7, fig:cry-what-a-filter-stops. Ion, molecule, clay, holes of a filter, sand and a clip on one scale of tens."""

import math

from _f2_07 import GOOD, PAPER, PUSH, tint

from chb.figlib import FULL, figure

N = 6.02214076e23
SUGAR = 1e7 * (342.3 / 1.59 / N) ** (1 / 3)              # nm, the edge of the room of one molecule in the crystal; 1.59 g/mL from PubChem
assert abs(SUGAR - 0.71) < 0.01 and abs(SUGAR ** 3 - 0.36) < 0.005 and 13000 < 1e4 / SUGAR < 15000
# from, to, in nanometres
THINGS = [("water", 0.28, 0.28, 1), ("sugar molecule", SUGAR, SUGAR, 2), ("clay", 100, 4e3, 1), ("sand", 62.5e3, 2e6, 1), ("clip", 3e7, 3e7, 2)]
COFFEE, LAB = (5e3, 20e3), (2e3, 11e3)


@figure("f2-07-what-a-filter-stops", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A scale of sizes from 0.1 nanometre to 100 millimetres in steps of ten. Water at 0.28 nanometre, a sugar molecule at 0.7 nanometre, and clay below 4 micrometres lie left "
            "of the band of the holes in coffee filters, from 5 to 20 micrometres. Sand from 0.06 to 2 millimetres and a paper clip lie right of it.")
def sizes(c):
    c.view(-1.3, 8.3, -1.5, 5.0)

    def x(nm):
        return math.log10(nm)
    a, b = x(COFFEE[0]), x(COFFEE[1])
    c.path([(a, 0), (b, 0), (b, 3.6), (a, 3.6)], closed=True, color=None, fill=tint(PAPER, 0.6))
    c.text(((a + b) / 2, 4.55), "holes of coffee filters", gap=0, size="small")
    c.text(((a + b) / 2, 3.95), "5 to 20 µm", gap=0, size="small")
    c.segment((-1.2, 0), (8.2, 0), width=0.9)
    for k in range(-1, 9):
        c.segment((k, 0), (k, -0.14), width=0.9)
    for k, words in ((-1, "0.1 nm"), (0, "1 nm"), (1, "10 nm"), (2, "100 nm"), (3, "1 µm"), (4, "10 µm"), (5, "100 µm"), (6, "1 mm"), (7, "10 mm"), (8, "10 cm")):
        c.text((k, -0.6), words, gap=0, size="small")
    for words, p, q, row in THINGS:
        colour = GOOD if q < COFFEE[0] else PUSH
        y = 0.75 * row
        if p == q:
            c.point((x(p), y), color=colour, r=2.4)
        else:
            c.segment((x(p), y), (x(q), y), color=colour, width=3.2)
        c.text(((x(p) + x(q)) / 2, y + 0.5), words, gap=0, size="small", color=colour)
    c.text((1.4, 2.95), "goes through", gap=0, color=GOOD)
    c.text((6.4, 2.95), "stays on the paper", gap=0, color=PUSH)
