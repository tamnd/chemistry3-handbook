"""A2, Chapter 13, fig:wrg-suspects. A board with five suspects of the formula C6H10."""

from _a2_13 import FULL, STRUT, board, figure, page, suspect


@figure("a2-13-problem-suspects", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="A board with five cards. 1 cyclohexene, a ring of six with a double bond. 2 bicyclo[2.2.0]hexane, two squares with a common side. "
            "3 bicyclo[2.1.1]hexane, a square with a bridge of two carbon atoms from corner to corner. 4 bicyclo[3.1.0]hexane, a ring of "
            "five and a ring of three with a common side. 5 spiro[2.3]hexane, a ring of three and a ring of four that share one atom.")
def problem_suspects(c):
    page(c, FULL, 2.4)
    board(c, 0.05, 0.05, 13.4, 6.0)
    c.text((6.73, 5.6), STRUT + r"suspects with the formula C$_6$H$_{10}$")
    names = (("cyclohexene", "cyclohexene"), ("bicyclo-2-2-0-hexane", "bicyclo[2.2.0]"), ("bicyclo-2-1-1-hexane", "bicyclo[2.1.1]"),
             ("bicyclo-3-1-0-hexane", "bicyclo[3.1.0]"), ("spiro-2-3-hexane", "spiro[2.3]"))
    for k, (record, name) in enumerate(names):
        suspect(c, f"structures/{record}.yaml", 1.42 + 2.655 * k, 2.7, 2.45, 3.9, [name, "" if k == 0 else "hexane"], number=k + 1, bond=0.8)
