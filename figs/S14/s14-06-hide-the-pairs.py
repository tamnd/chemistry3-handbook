"""S14, Chapter 6, fig:shp-hide-the-pairs. Methane, ammonia and water without and with their lone pairs."""

from _s14 import page
from _s14_06 import ANGLE, bent, pyramid, shape

from chb.figlib import FULL, domains, figure


@figure("s14-06-hide-the-pairs", size=(FULL, 2.75), kind="molecule-3d",
        alt="Two rows of three models: methane, ammonia and water. In the upper row there are only atoms: a tetrahedron, a low pyramid and a "
            "bent molecule. In the lower row orange drops stand for the lone pairs: none in methane, one in ammonia, two in water.")
def hide(c):
    page(c, FULL, 2.75)
    rows = ((3.05, "C", "$\\mathrm{CH_4}$", 0, domains.directions(4)[0], 25), (7.1, "N", "$\\mathrm{NH_3}$", 1, pyramid(ANGLE["NH3"]), 25),
            (11.2, "O", "$\\mathrm{H_2O}$", 2, bent(ANGLE["H2O"]), 30))
    for x, a, name, lone, way, turn in rows:
        for y, off in ((5.25, True), (2.0, False)):
            shape(c, 4, lone, places=way, turn=turn, tilt=10, scale=0.96, at=(x, y), centre=a, ends="H", bond=1.3, hide=off)
        c.text((x, 0.3), f"{name}: {lone or 'no'} lone pair{'s' if lone != 1 else ''}", size="small")
    c.text((0.85, 5.2), "only atoms", size="small")
    c.text((0.85, 2.0), "all groups", size="small")
    c.segment((0.2, 3.72), (13.2, 3.72), color="light", width=0.8)
