"""Q1, Chapter 8, fig:hli-check-hydride. Four invented energies of an ion and the line of the atom that is left."""

from _q1_08 import INK, MOST, TOTAL, level, page, text

from chb.figlib import figure

H = 2.2


@figure("q1-08-check-hydride", size=(MOST, H), kind="graph",
        alt="An arrow of energy without numbers. A dashed line across is the atom and a free electron. The levels A and D lie above the line, A higher than D. The levels B and C lie below it, C lower than B.")
def check(c):
    page(c, MOST, H)
    c.path([(0.5, 0.35), (0.5, 4.75)], color=INK, width=0.6, arrow="->")
    text(c, 0.5, 4.75, "energy", INK, "right", gap=4)
    line = 2.75
    c.path([(0.5, line), (11.9, line)], color=TOTAL, width=1.2, dash="dashed")
    text(c, 11.9, line, "atom and a free electron", INK, "above left", gap=4)
    for x, y, name in ((1.9, 3.95, "A"), (4.2, 2.05, "B"), (6.5, 1.15, "C"), (6.7, 3.25, "D")):
        level(c, x - 0.8, x + 0.8, y)
        text(c, x - 0.8, y, name, INK, "left", gap=4, size="")
