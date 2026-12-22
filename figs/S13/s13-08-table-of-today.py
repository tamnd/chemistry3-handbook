"""S13, Chapter 8, fig:men-table-of-today. The periodic table with metals, non-metals and the elements between."""

from _s13 import BETWEEN, METAL, NONMETAL
from _s13_08_table import HYDROGEN, PALE, pale

from chb.figlib import FULL, figure, ptable


@figure("s13-08-table-of-today", size=(FULL, 3.1), kind="periodic-table",
        alt="The periodic table of 118 elements with the groups 1 to 18 and the periods 1 to 7. Metals fill the left and the middle. Non-metals "
            "stand at the top right. Six elements between them, B, Si, Ge, As, Sb and Te, stand along a border like stairs. Hydrogen has its "
            "own colour. 21 cells are white: astatine, francium and the elements from 100 on.")
def table(c):
    ptable.ptable(c, colours=PALE)
    for x, y, colour, words in ((3.0, -0.55, METAL, "metal"), (3.0, -1.35, BETWEEN, "between"), (6.2, -0.55, NONMETAL, "non-metal"), (6.2, -1.35, HYDROGEN, "hydrogen"),
                                (3.0, -2.15, None, "never seen as a piece")):
        c.path([(x, y - 0.28), (x + 0.7, y - 0.28), (x + 0.7, y + 0.28), (x, y + 0.28)], closed=True, color="muted", width=0.6, fill=pale(colour) if colour else "white")
        c.text((x + 0.9, y), words, pos="right", gap=0, size="footnotesize")
