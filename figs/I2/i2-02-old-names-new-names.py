"""I2, Chapter 2, fig:lig-old-new. Ligands in older and in newer words."""

from _i2_02 import STRUT, f, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

ROWS = ((f("Cl", "-"), "chloro", "chlorido"), (f("Br", "-"), "bromo", "bromido"), (f("CN", "-"), "cyano", "cyanido"),
        (f("OH", "-"), "hydroxo", "hydroxido"), (f("H2O"), "aquo", "aqua"), (f("NH3"), "ammine", "ammine, as before"),
        (r"$\mathrm{NO_2^{-}}$, by its N", "nitro", r"nitrito-$\kappa$N"), (r"$\mathrm{NO_2^{-}}$, by one O", "nitrito", r"nitrito-$\kappa$O"),
        ("en", "ethylenediamine", "ethane-1,2-diamine"))


@figure("i2-02-old-names-new-names", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="A table with three columns: the ligand, its name in old papers, its name now. Chloro is chlorido, bromo bromido, cyano cyanido, hydroxo hydroxido, "
            "aquo aqua. Ammine stays. Nitro is nitrito-kappa-N, and nitrito is nitrito-kappa-O. Ethylenediamine is ethane-1,2-diamine.")
def old_names_new_names(c):
    page(c, FULL, 2.5)
    t = tb.Table(c, [[STRUT + x for x in row] for row in ROWS], head=["the ligand", "in old papers", "now"], height=0.6, widths=[3.8, 4.4, 5.0],
                 at=(0.12, 6.2), align=["left", "left", "left"])
    for k in (6, 7):
        t.tint(row=k, color="#B45309", k=0.88)
