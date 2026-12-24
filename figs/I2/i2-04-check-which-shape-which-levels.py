"""I2, Chapter 4, fig:cfs-check-levels. Three patterns of levels without names."""

from _i2_04 import FOUR, GREY, RING, SIX, energies, page, stair

from chb.figlib import FULL, figure


@figure("i2-04-check-which-shape-which-levels", size=(FULL, 2.0), aspect="auto", kind="energy-profile",
        alt="Three patterns of five levels, named A, B and C. A has three above and two below, close together. B has one high, one in the middle, "
            "then two together and one a little lower. C has two above and three below, far apart.")
def check_which_shape_which_levels(c):
    page(c, FULL, 2.0)
    six, four, flat = energies(SIX), energies(FOUR), energies(RING)
    y = 2.6
    for x, name, rows in ((2.4, "A", ((four["xy"], 3), (four["z2"], 2))), (6.7, "B", ((flat["x2-y2"], 1), (flat["xy"], 1), (flat["xz"], 2), (flat["z2"], 1))),
                          (11.0, "C", ((six["z2"], 2), (six["xy"], 3)))):
        assert sum(n for _, n in rows) == 5 and abs(sum(n * e for e, n in rows)) < 1e-9
        c.segment((x - 1.3, y), (x + 1.3, y), color="light", width=0.8, dash="dashed")
        stair(c, x, y, 1.05, [(e, n, GREY, "") for e, n in rows])
        c.text((x, 0.35), rf"\strut {name}", gap=0)
