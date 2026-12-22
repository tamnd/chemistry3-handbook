"""F4, Chapter 3, fig:sal-nitrogen-oxides. Five oxides of nitrogen as Lewis structures with their names."""

from _f4_ions import named
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

ROWS = ((4.8, (("dinitrogen-monoxide", "N_2O", (2, 1), 1.7), ("nitrogen-monoxide", "NO", (1, 1), 6.7),
               ("nitrogen-dioxide", "NO_2", (1, 2), 11.4))),
        (0.95, (("dinitrogen-tetroxide", "N_2O_4", (2, 4), 3.2), ("dinitrogen-pentoxide", "N_2O_5", (2, 5), 9.9))))


@figure("f4-03-five-nitrogen-oxides", size=(FULL, 2.85), aspect="auto", kind="structure",
        alt="Lewis structures of five molecules of nitrogen and oxygen with formula and name: dinitrogen monoxide, N2O, "
            "nitrogen monoxide, NO, and nitrogen dioxide, NO2, each of these two with a single electron on nitrogen, "
            "dinitrogen tetroxide, N2O4, and dinitrogen pentoxide, N2O5.")
def five_nitrogen_oxides(c):
    page(c, FULL, 2.85)
    for low, row in ROWS:
        for name, sym, count, x in row:
            mol = molecules.structure(f"structures/{name}.yaml")
            assert tuple(sum(a.symbol == s for a in mol.atoms) for s in "NO") == count
            named(c, name, x, low + (1.3 if low > 2 else 1.6), low, sym, 0, name.replace("-", " "), bond=0.85)
