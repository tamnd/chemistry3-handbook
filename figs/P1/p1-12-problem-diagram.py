"""P1, Chapter 12, fig:mag-problem-diagram. Two level diagrams for the problems: one without a name, and an empty one."""

from _p1_12 import DOWN, UP, ladder, level, molecule_levels, order

from chb.figlib import FULL, figure


@figure("p1-12-problem-diagram", size=(FULL, 2.9), kind="energy-profile",
        alt="Two level diagrams. (a) Three lower levels, one sigma and two pi, hold two electrons each. Of the two pi star "
            "levels above, one holds two electrons and the other one. The sigma star level is empty. (b) Left the three 2p "
            "levels of nitrogen with one electron each, right, a little lower, those of oxygen with four electrons. The levels "
            "of the molecule between them are empty.")
def problem_diagram(c):
    c.fixed = 1.0
    rows = ladder(9, False)
    assert order(rows) == (1.5, 1)
    molecule_levels(c, 0, 0, rows, half=0.34, k=1.35, size=0.5)
    c.text((0, 2.75), "(a) without a name", pos="above", gap=2)
    x = 7.3
    left, right = 0.3, -0.35
    for i in range(3):
        level(c, x - 3.7 + 0.7 * i, left, 0.27, arrows="u", size=0.45)
        level(c, x + 2.3 + 0.7 * i, right, 0.27, arrows=("ud", "u", "u")[i], size=0.45)
    for q, wide in ((-1.65, 0.7), (-0.9, 0.34), (1.15, 0.7), (1.85, 0.34)):
        c.segment((x - 1.98, left), (x - wide, q), color="muted", width=0.6, dash="dashed")
        c.segment((x + 1.98, right), (x + wide, q), color="muted", width=0.6, dash="dashed")
    for q, col in ((-1.65, DOWN), (1.15, UP)):
        for s in (-0.36, 0.36):
            level(c, x + s, q, 0.28, col)
    level(c, x, -0.9, 0.28, DOWN)
    level(c, x, 1.85, 0.28, UP)
    c.label((x, -1.72), r"\pi", pos="below", gap=2, color=DOWN)
    c.label((x, -0.84), r"\sigma", pos="above", gap=2, color=DOWN)
    c.label((x, 1.08), r"\pi^*", pos="below", gap=2, color=UP)
    c.label((x, 1.9), r"\sigma^*", pos="above", gap=2, color=UP)
    c.label((x - 3.0, left - 0.35), r"2\mathrm{p}\ \text{of}\ \mathrm{N}", pos="below", gap=1)
    c.label((x + 3.0, right - 0.35), r"2\mathrm{p}\ \text{of}\ \mathrm{O}", pos="below", gap=1)
    c.text((x, 2.75), "(b) to be filled: NO", pos="above", gap=2)
