"""I2, Chapter 8, fig:mlo-reasons-missing. Eight ligands with the atom that holds, the charge and the gap, and an empty column for the reason."""

from _i2_04 import digits
from _i2_08 import page
from _i2_numbers import GAP
from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = (("[CrCl6]3-", r"$\mathrm{Cl^-}$", "Cl", "$1-$"), ("[CrF6]3-", r"$\mathrm{F^-}$", "F", "$1-$"), ("[Cr(H2O)6]3+", r"$\mathrm{H_2O}$", "O", "0"),
        ("[Cr(C2O4)3]3-", r"oxalate, $\mathrm{C_2O_4^{2-}}$", "O", "$2-$"), ("[Cr(NH3)6]3+", r"$\mathrm{NH_3}$", "N", "0"), ("[Cr(en)3]3+", "en", "N", "0"),
        ("[Cr(CN)6]3-", r"$\mathrm{CN^-}$", "C", "$1-$"), ("Cr(CO)6", r"$\mathrm{CO}$, with Cr(0)", "C", "0"))


@figure("i2-08-row-with-reasons-missing", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table with eight ligands in the order of the gap on chromium: chloride, fluoride, water, oxalate, ammonia, en, cyanide and carbon monoxide. Columns: the atom that holds, "
            "Cl, F, O, O, N, N, C, C; the charge, 1 minus, 1 minus, 0, 2 minus, 0, 0, 1 minus, 0; the gap from 13,000 to 34,150; and a column for the reason with a question mark in each row.")
def row_with_reasons_missing(c):
    page(c, FULL, 2.75)
    rows = [[r"\strut ligand", r"\strut holds with", r"\strut charge", r"\strut gap, cm$^{-1}$", r"\strut why here?"],
            *([r"\strut " + b, r"\strut " + e, r"\strut " + q, r"\strut " + digits(GAP[a][0]), r"\strut ?"] for a, b, e, q in ROWS)]
    Table(c, rows, height=0.73, widths=[4.0, 2.2, 1.9, 2.4, 2.4], at=(0.25, 6.8), align=["left", *(["center"] * 4)])
    assert [GAP[r[0]][0] for r in ROWS] == sorted(GAP[r[0]][0] for r in ROWS)
