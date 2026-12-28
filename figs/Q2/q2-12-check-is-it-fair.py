"""Q2, Chapter 12, fig:err-fair-check. Six comparisons of a computed number with a reference."""
from _q2_12 import FULL, STRUT, figure, lines, page, table


@figure("q2-12-check-is-it-fair", size=(FULL, 2.75), kind="drawing",
        alt="A table with six rows, A to F. Each row has a computed number on the left and a reference on the right.")
def chart(c):
    page(c, FULL, 2.75)
    body = [["", "computed", "the reference beside it"],
            ["A", "length of $\\mathrm{N_2}$ at the lowest point", "measured length at the lowest point"],
            ["B", "energy $E$ of a reaction, nuclei at rest", "measured Gibbs energy at 298 K"],
            ["C", "wavenumber of a perfect spring", "band in the spectrum"],
            ["D", "gap of two shapes, cheap method", "same gap, same structures, better method"],
            ["E", "Gibbs energy at 298 K", "measured Gibbs energy at 373 K"],
            ["F", "energy of one molecule in the gas", "heat of melting, from the liquid"]]
    table(c, 0.1, 6.85, (0.9, 6.2, 6.1), body, h=0.94, left=(0, 1, 2), lines_at=(2, 3, 4, 5, 6))
