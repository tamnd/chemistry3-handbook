"""F2, Chapter 13, fig:was-lab-forty. Our sorting of 40 substances of the registry. The numbers are those of the table in the lab."""

from _f2_01 import number
from _f2_13_store import ACID, GOOD, OXIDIZER, SOLID, SOLVENT, STEEL, tint, words

from chb.figlib import FULL, figure

GROUPS = ((["liquids", "that burn"], SOLVENT, (2, 13, 15, 16, 18, 21, 27)), (["acids"], ACID, (7, 9, 23, 24, 28, 29, 33, 36)), (["oxidizers"], OXIDIZER, (19, 26, 30)),
          (["bases"], GOOD, (6, 25, 32, 34)), (["salts and", "other solids"], SOLID, (3, 4, 5, 8, 10, 11, 20, 38, 39, 40)))
NONE = (12, 14, 31, 35, 37)
BOTH = ((0, (1, 17)), (1, (22,)))
assert sorted([n for g in GROUPS for n in g[2]] + list(NONE) + [n for _, b in BOTH for n in b]) == list(range(1, 41))


@figure("f2-13-lab-forty-bottles", size=(FULL, 2.8), kind="graph",
        alt="Columns of numbered circles. Liquids that burn: 2, 13, 15, 16, 18, 21, 27. Acids: 7, 9, 23, 24, 28, 29, 33, 36. Oxidizers: 19, 26, 30. Bases: 6, 25, 32, 34. Salts and other solids: 3, 4, 5, 8, 10, 11, 20, 38, 39, 40. "
            "Between liquids that burn and acids stand 1 and 17, between acids and oxidizers stands 22. In a box outside: 12, 14, 31, 35, 37.")
def forty(c):
    c.view(0, 13.4, 0, 6.12)
    for i, (name, colour, items) in enumerate(GROUPS):
        x = 1.05 + 2.3 * i
        c.segment((x - 0.68, 1.12), (x + 0.68, 1.12), color=colour, width=2.2)
        for k, n in enumerate(items):
            number(c, (x - 0.33 + 0.66 * (k % 2), 1.52 + 0.68 * (k // 2)), n, colour, r=0.27)
        words(c, x, 0.68, name, color=colour)
        words(c, x, 1.52 + 0.68 * ((len(items) + 1) // 2) + 0.1, str(len(items)), color=colour)
    for i, items in BOTH:
        x = 1.05 + 2.3 * i + 1.15
        for k, n in enumerate(items):
            number(c, (x, 4.9 + 0.68 * (len(items) - 1 - k)), n, STEEL, r=0.27)
        for side in (-0.85, 0.85):
            c.arrow((x + 0.4 * side, 4.62), (x + side, 4.62 - 0.36 if side else 0), color=STEEL, width=0.9)
    words(c, 5.0, 5.35, "each of these three fits in two groups", pos="right", color=STEEL)
    c.rounded_rect(11.75, 1.12, 13.2, 4.75, 0.1, fill=tint(STEEL, 0.9), color=STEEL, width=1.0)
    for k, n in enumerate(NONE):
        number(c, (12.47, 4.3 - 0.68 * k), n, STEEL, r=0.27)
    words(c, 12.47, 0.68, ["in none", "of the five"], color=STEEL)
