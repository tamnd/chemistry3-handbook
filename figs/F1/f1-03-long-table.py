"""F1, Chapter 3, fig:bal-long-table. The table of the long equation. G stands for the first substance."""

from _f1_03 import RED, grid, rank, table

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

G = "Cr7N66H96C42O24"
LIST = (G, "KMnO4", "H2SO4", "K2Cr2O7", "MnSO4", "CO2", "KNO3", "K2SO4", "H2O")
ROWS = ("Cr", "C", "N", "Mn", "K", "S", "H", "O")
A = table(LIST, ROWS)
assert rank(A) == 8
SHORT = [i for i, r in enumerate(A) if sum(x > 0 for x in r) == 2]
assert [ROWS[i] for i in SHORT] == ["Cr", "C", "N", "Mn"]


@figure("f1-03-long-table", size=(FULL, 3.2), kind="drawing",
        alt="A table of eight rows, Cr, C, N, Mn, K, S, H and O, and nine columns. The first column, G, has 7, 42, 66, 0, 0, 0, 96 and 24. The rows of "
            "Cr, C, N and Mn have two entries only and are shaded.")
def long_table(c):
    heads = [r"\mathrm{G}"] + [ch.tex(s) for s in LIST[1:]]
    grid(c, (2.0, 7.0), A, dx=1.9, dy=0.88, heads=heads, names=[rf"\mathrm{{{e}}}" for e in ROWS], gap=0.8, head_gap=1.0,
         shade={(i, j): RED for i in SHORT for j in range(9)})
    c.view(-0.4, 18.6, 0.2, 8.5)
