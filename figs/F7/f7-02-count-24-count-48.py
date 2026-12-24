"""F7, Chapter 2, fig:knd-count. The moves of methane and of sulfur hexafluoride in rows, with the place where each of them is found."""

from _f7 import colour, move, page
from _f7_02 import box_name, read, show

from chb.figlib import FULL, figure

METHANE = [("E", 1, "nothing to point at"), ("C3", 8, "through a hydrogen atom"), ("C2", 3, "between two hydrogen atoms"), ("S4", 6, "on the same lines"), ("sd", 6, "through two hydrogen atoms")]
FLUORIDE = [("E", 1, "nothing to point at"), ("C3", 8, "through corners of the cube"), ("C2'", 6, "through edges of the cube"), ("C4", 6, "through fluorine atoms"), ("C2", 3, "on the same lines"),
            ("i", 1, "the sulfur atom"), ("S6", 8, "through corners of the cube"), ("sd", 6, "between fluorine atoms"), ("S4", 6, "through fluorine atoms"), ("sh", 3, "through four fluorine atoms")]


@figure("f7-02-count-24-count-48", size=(FULL, 3.0), kind="drawing",
        alt="Two lists. Methane: E, 8 C3 through a hydrogen atom, 3 C2 between two hydrogen atoms, 6 S4 on the same lines, 6 sigma d through two hydrogen atoms; together 24. Sulfur hexafluoride: E, 8 C3 and 6 C2 prime through corners and edges of the cube, 6 C4 and 3 C2 through fluorine atoms, i at the sulfur atom, 8 S6, 6 sigma d, 6 S4 and 3 sigma h; together 48.")
def lists(c):
    page(c, FULL, 3.0)
    for x, name, rows, total, file, scale in ((0.3, "Td", METHANE, 24, "methane", 0.72), (6.95, "Oh", FLUORIDE, 48, "sulfur-hexafluoride", 0.34)):
        assert sum(n for _, n, _ in rows) == total
        c.label((x + 0.55, 7.15), box_name(name), pos="center", size="large")
        c.text((x + 1.3, 7.15), f"{total} moves", pos="right", gap=0)
        c.segment((x, 6.75), (x + 6.2, 6.75), color="ink", width=0.9)
        for k, (kind, n, where) in enumerate(rows):
            y = 6.35 - 0.62 * k
            c.label((x + 0.55, y), move(kind, n), pos="center", color=colour(kind))
            c.text((x + 1.3, y), where, pos="right", gap=0, size="footnotesize")
        if name == "Td":
            show(c, read(file), (24, 20, scale, (x + 3.1, 1.7)))
    c.segment((6.7, 0.3), (6.7, 7.4), color="light", width=0.7)
