"""F7, Chapter 8, fig:wig-by-atoms. Eight molecules: all movements, without travel, without turning."""

from _f7 import SAME, TURN, page, tint
from _f7_08 import STRETCH, formula, square

from chb.figlib import FULL, figure

ONES = (("H2O", 3, 0), ("CO2", 3, 1), ("NH3", 4, 0), ("BF3", 4, 0), ("CH4", 5, 0), ("C2H4", 6, 0), ("SF6", 7, 0), ("C6H6", 12, 0))


@figure("f7-08-count-by-atoms", size=(FULL, 2.75), kind="drawing",
        alt="A table with eight rows and a bar of small boxes in each row. All movements, without travel, without turning: water 9, 6, 3. Carbon dioxide 9, 6, 4. Ammonia and boron trifluoride 12, 9, 6. Methane 15, 12, 9. Ethene 18, 15, 12. Sulfur hexafluoride 21, 18, 15. Benzene 36, 33, 30. Three boxes of each bar are grey for travel, three light blue for turning, two for carbon dioxide, and the others dark for the vibrations.")
def by_atoms(c):
    page(c, FULL, 2.75)
    for x, words in ((2.6, "3N"), (3.75, "-3"), (4.9, "-3")):
        c.label((x, 6.45), words, pos="center", size="small")
    c.segment((0.4, 6.15), (13.0, 6.15), color="muted", width=0.8)
    have = []
    for k, (f, n, line) in enumerate(ONES):
        y = 5.75 - 0.68 * k
        turns = 3 - line
        have.append(3 * n - 3 - turns)
        c.label((0.5, y), formula(f), pos="right", gap=0)
        for x, v in ((2.6, 3 * n), (3.75, 3 * n - 3), (4.9, have[-1])):
            c.label((x, y), str(v), pos="center", color=STRETCH if x > 4 else "ink")
        if line:
            c.label((4.32, y), "-2", pos="center", size="footnotesize", color="mutedtext")
        for j in range(3 * n):
            x = 5.75 + 0.2 * j
            fill = tint(SAME, 0.55) if j < 3 else tint(TURN, 0.6) if j < 3 + turns else STRETCH
            square(c, (x, y - 0.17), (x + 0.16, y + 0.17), color=None, fill=fill)
    assert have == [3, 4, 6, 6, 9, 12, 15, 30]
    for x, words, fill in ((9.4, "travel", tint(SAME, 0.55)), (10.75, "turn", tint(TURN, 0.6)), (11.85, "shake", STRETCH)):
        square(c, (x, 6.3), (x + 0.16, 6.64), color=None, fill=fill)
        c.text((x + 0.28, 6.45), words, pos="right", gap=0, size="small")
