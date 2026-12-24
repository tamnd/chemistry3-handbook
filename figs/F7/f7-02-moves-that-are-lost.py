"""F7, Chapter 2, fig:knd-lost. From methane one step down to one chlorine atom and another step down to two."""

from _f7 import colour, move, page
from _f7_02 import box_name, ce, read, show

from chb.figlib import FULL, figure

STEPS = [((6.73, 5.35), "methane", "CH4", "Td", (24, 20), 0.72, [("E", 1), ("C3", 8), ("C2", 3), ("S4", 6), ("sd", 6)]),
         ((2.3, 1.75), "chloromethane", "CH3Cl", "C3v", (24, 16), 0.62, [("E", 1), ("C3", 2), ("sv", 3)]),
         ((8.6, 1.35), "dichloromethane", "CH2Cl2", "C2v", (40, 16), 0.58, [("E", 1), ("C2", 1), ("sv", 2)])]


@figure("f7-02-moves-that-are-lost", size=(FULL, 2.8), kind="drawing",
        alt="Methane at the top with 24 moves: E, 8 C3, 3 C2, 6 S4, 6 sigma d. An arrow leads down to the left to chloromethane, with E, 2 C3 and 3 sigma v, 6 moves. Another arrow leads down to the right to dichloromethane, with E, C2 and 2 sigma v, 4 moves. No arrow connects the two.")
def stair(c):
    page(c, FULL, 2.8)
    for (x, y), file, formula, name, view, scale, moves in STEPS:
        total = sum(n for _, n in moves)
        assert total == {"Td": 24, "C3v": 6, "C2v": 4}[name]
        show(c, read(file), (*view, scale, (x - 0.3 - (1.2 if name == "Td" else 0), y)))
        left = x + 1.0 - (1.2 if name == "Td" else 0)
        c.label((left + 0.5, y + 0.5), ce(formula), pos="center")
        c.label((left + 1.85, y + 0.5), box_name(name), pos="center")
        c.text((left + 3.15, y + 0.5), f"{total} moves", size="footnotesize")
        for j, (kind, n) in enumerate(moves):
            c.label((left + 0.35 + 0.95 * j, y - 0.15), move(kind, n), pos="center", color=colour(kind))
    c.arrow((4.9, 4.3), (3.4, 3.1), width=1.4)
    c.arrow((8.0, 4.0), (9.2, 2.75), width=1.4)
    c.text((3.0, 3.95), "one atom marked", size="footnotesize")
    c.text((10.4, 3.55), "two atoms marked", size="footnotesize")
