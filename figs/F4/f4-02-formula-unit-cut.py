"""F4, Chapter 2, fig:sym-six-equal. One layer of rock salt: a sodium ion has four equal neighbours here, and two more in the next layers."""

from _f4_signs import MARK, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SALT = ch.rock_salt()
N, _, OF = ch.neighbours(SALT, k=[s for s, _ in ch.sites(SALT)].index("Cl-"))[:3]
assert N == 6


@figure("f4-02-formula-unit-cut", size=(FULL, 2.2), aspect="auto", kind="crystal",
        alt="A layer of a salt crystal from above, sodium and chloride ions by turns like the fields of a chess board. From one sodium "
            "ion lines of equal length go to four chloride ions. Two more are in front of the page and behind it: six in all.")
def formula_unit_cut(c):
    page(c, FULL, 2.2)
    s, x0, y0 = 1.02, 1.0, 0.75
    for i in range(7):
        for j in range(5):
            if (i, j) == (3, 2):
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    c.segment((x0 + s * i, y0 + s * j), (x0 + s * (i + dx), y0 + s * (j + dy)), color=MARK, width=4.5)
    for i in range(7):
        for j in range(5):
            na = (i + j) % 2 == 1
            ch.atom(c, (x0 + s * i, y0 + s * j), "Na" if na else "Cl", r=0.29 if na else 0.42, charge=1 if na else -1, size="scriptsize")
    c.path([(x0 + 3 * s + 0.36 * u, y0 + 2 * s + 0.36 * v) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, color=MARK, width=1.8)
    for k, (w, colour) in enumerate((("four in this layer", "ink"), ("one in front of the page", "ink"), ("one behind it", "ink"),
                                     ("six equal neighbours", MARK))):
        c.text((8.35, 4.0 - 0.68 * k - (0.25 if k == 3 else 0)), STRUT + w, pos="right", gap=0, color=colour)
    c.segment((8.35, 1.98), (12.6, 1.98), color="light", width=0.9)
