"""I2, Chapter 5, fig:hue-charge-table. The charge of eight ligands beside the gap that they make on chromium."""

from _i2_05 import digits, page
from _i2_numbers import GAP
from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = (("[CrCl6]3-", r"$\mathrm{Cl^-}$", "$1-$"), ("[CrF6]3-", r"$\mathrm{F^-}$", "$1-$"), ("[Cr(H2O)6]3+", r"$\mathrm{H_2O}$", "0"),
        ("[Cr(C2O4)3]3-", r"$\mathrm{C_2O_4^{2-}}$", "$2-$"), ("[Cr(NH3)6]3+", r"$\mathrm{NH_3}$", "0"), ("[Cr(CN)6]3-", r"$\mathrm{CN^-}$", "$1-$"),
        ("Cr(CO)6", r"$\mathrm{CO}$", "0"))


@figure("i2-05-series-is-not-charge", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="A table with seven ligands in the order of the gap on chromium. Chloride, charge 1 minus, 13,000. Fluoride, 1 minus, 16,050. Water, 0, 17,400. Oxalate, 2 minus, 17,544. Ammonia, 0, "
            "21,500. Cyanide, 1 minus, 26,600. Carbon monoxide, 0, 34,150, with chromium(0).")
def series_is_not_charge(c):
    page(c, FULL, 1.55)
    rows = [[r"\strut ligand", *(r[1] for r in ROWS)], [r"\strut its charge", *(r[2] for r in ROWS)],
            [r"\strut gap, cm$^{-1}$", *(digits(GAP[r[0]][0]) + ("*" if "CO)" in r[0] else "") for r in ROWS)]]
    Table(c, rows, height=0.85, widths=[2.4, *([1.52] * 7)], at=(0.2, 3.65), align=["left", *(["center"] * 7)])
    c.text((0.2, 0.5), r"\strut * chromium(0) in $\mathrm{Cr(CO)_6}$, the others chromium(III)", pos="right", gap=0, color="muted")
    assert [GAP[r[0]][0] for r in ROWS] == sorted(GAP[r[0]][0] for r in ROWS)
