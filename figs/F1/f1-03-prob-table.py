"""F1, Chapter 3, fig:bal-prob-table. Three atom tables with a row for the charge. One number of the charge is wrong."""

from _f1_03 import grid, table

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ONE = (("Cr2O7^2-", "H^+", "Cr^3+", "H2O"), ("Cr", "O", "H", "q"))
TWO = (("Ba^2+", "SO4^2-", "BaSO4"), ("Ba", "S", "O", "q"))
THREE = (("Fe^3+", "I^-", "Fe^2+", "I2"), ("Fe", "I", "q"))
TABLES = [table(*t) for t in (ONE, TWO, THREE)]
assert TABLES[0][-1] == [-2, 1, 3, 0] and TABLES[1][-1] == [2, -2, 0] and TABLES[2][-1] == [3, -1, 2, 0]
TABLES[2][-1] = [3, -1, 2, -2]   # the mistake that the reader looks for


@figure("f1-03-prob-table", size=(FULL, 1.9), kind="drawing",
        alt="Three tables. First: dichromate, H+, Cr3+ and water with the charges -2, 1, 3, 0. Second: barium ion, sulfate ion and barium sulfate with 2, -2, 0. "
            "Third: Fe3+, iodide, Fe2+ and iodine with 3, -1, 2, -2.")
def prob_table(c):
    for x, dx, (sp, rows), A in zip((0.9, 9.0, 15.6), (1.5, 1.45, 1.3), (ONE, TWO, THREE), TABLES, strict=True):
        names = [r"\text{charge}" if e == "q" else rf"\mathrm{{{e}}}" for e in rows]
        grid(c, (x, 3.5), A, dx=dx, dy=0.85, heads=[ch.tex(s) for s in sp], names=names, head_gap=1.0, size="footnotesize")
    c.view(-1.6, 20.4, 0.3, 5.0)
