"""S14, Chapter 1, fig:tie-table-of-ways. The way, what holds what, an example, and the chapter."""

from _s14 import table
from _s14_01 import page

from chb.figlib import FULL, figure


@figure("s14-01-table-of-three-ways", size=(FULL, 1.6), kind="drawing",
        alt="A table with three rows. Give: metal with non-metal, plus ions and minus ions hold each other, salt, Chapter 2. Share: non-metals, two nuclei "
            "hold one pair, hydrogen and water, Chapter 4. Pool: metal, plus ions and the electrons of all, copper, Chapter 8.")
def three_rows(c):
    page(c, FULL, 1.6)
    table(c, 0.08, 3.95, (1.6, 3.6, 4.7, 1.9, 1.5),
          ((r"\textbf{give}", "metal, non-metal", "plus ions, minus ions", r"$\mathrm{NaCl}$", "2"),
           (r"\textbf{share}", "non-metal, non-metal", "two nuclei, one pair", r"$\mathrm{H_2},\ \mathrm{H_2O}$", "4"),
           (r"\textbf{pool}", "metal alone", "plus ions, electrons of all", r"$\mathrm{Cu}$", "8")),
          heads=("the way", "who", "what holds what", "example", "chapter"), high=1.0, head=0.7)
