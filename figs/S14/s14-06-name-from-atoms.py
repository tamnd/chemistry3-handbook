"""S14, Chapter 6, fig:shp-name-from-atoms. Four groups each time, and three names, as a table."""

from _s14 import page, table
from _s14_06 import ANGLE, bent, pyramid, shape

from chb.figlib import FULL, domains, figure

ROWS = [("CH_4", "C", 0, domains.directions(4)[0], "tetrahedron"), ("NH_3", "N", 1, pyramid(ANGLE["NH3"]), "low pyramid"), ("H_2O", "O", 2, bent(ANGLE["H2O"]), "bent")]


def model(way, lone, centre, off):
    return lambda c, x, y: shape(c, 4, lone, places=way, turn=28, tilt=10, scale=0.72, at=(x, y - 0.05 - 0.18 * (lone == 0) + 0.12 * (lone > 0 and off)),
                                 centre=centre, ends="H", bond=1.2, hide=off)


@figure("s14-06-name-from-atoms", size=(FULL, 3.1), kind="molecule-3d",
        alt="A table with three rows. Methane: four groups, none of them a lone pair, name tetrahedron. Ammonia: four groups, one a lone pair, "
            "name low pyramid. Water: four groups, two of them lone pairs, name bent. Each row has a model with all groups and one with "
            "only the atoms.")
def names(c):
    page(c, FULL, 3.1)
    rows = [[f"$\\mathrm{{{f}}}$", model(w, k, a, False), f"4, with {k or 'no'} lone pair{'s' if k != 1 else ''}", model(w, k, a, True), name] for f, a, k, w, name in ROWS]
    table(c, 0.2, 7.75, [1.5, 2.9, 3.5, 2.9, 2.2], rows, heads=["molecule", "all groups", "count", "only the atoms", "name"], high=2.35)
