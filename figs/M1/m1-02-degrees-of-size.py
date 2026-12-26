"""M1, Chapter 2, fig:gnt-degrees. The same rings in chains of four lengths, after Table 11 of the lecture."""

from _m1_02 import CHAIN, FULL, bold, figure, page, say, table, thread_of

ROWS = [[bold("units"), "", bold("the solid"), bold("in a solvent")],
        ["1 to 10", "", ["a powder,", "no fibres, no films"], ["dissolves at once,", "the solution is thin"]],
        ["10 to 100", "", ["a powder, partly firm,", "no fibres, no films"], ["dissolves without swelling,", "the solution is a little thick"]],
        ["100 to 500", "", ["fibrous and firm,", "makes fibres and films"], ["swells and dissolves,", "the solution is thick"]],
        ["500 to 3000", "", ["long fibres, firm and tough,", "makes fibres and films"], ["swells much, dissolves slowly,", "the solution is a jelly"]]]


@figure("m1-02-degrees-of-size", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="A table with four rows for chains of 1 to 10, 10 to 100, 100 to 500 and 500 to 3000 units, each with a chain drawn longer and longer. From top to bottom the solid goes from a powder to long tough fibres, and the solution from thin to a jelly.")
def degrees(c):
    page(c, FULL, 2.75)
    mids = table(c, 0.1, 6.85, [1.9, 2.35, 4.35, 4.65], ROWS, [0.6, 1.45, 1.45, 1.45, 1.45], inks=[CHAIN, "ink", "ink", "ink"])
    for y, n in zip(mids[1:], (5, 24, 70, 210), strict=True):
        thread_of(c, 3.15, y, n)
    assert say
