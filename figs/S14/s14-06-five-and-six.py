"""S14, Chapter 6, fig:shp-five-and-six. Phosphorus pentafluoride and sulfur hexafluoride."""

from _s14 import page
from _s14_06 import SHARED, shape

from chb.figlib import WIDE, domains, figure, models, tint


@figure("s14-06-five-and-six", size=(WIDE, 2.0), kind="molecule-3d",
        alt="Left, phosphorus pentafluoride: three F in a pale flat triangle round P with 120 degrees, one F above and one below with 90 "
            "degrees to it. Right, sulfur hexafluoride: four F in a pale square round S, one above and one below, 90 degrees everywhere.")
def five_six(c):
    page(c, WIDE, 2.0)
    for n, x, centre, turn, marks in ((5, 2.75, "P", 12, [(1, 3, r"120^\circ", 0.62), (4, 1, r"90^\circ", 0.75)]), (6, 8.05, "S", 28, [(1, 3, r"90^\circ", 0.7)])):
        way = domains.directions(n)[0]
        view = {"turn": turn, "tilt": 20.0, "at": (x, 2.85), "scale": 0.95}
        ring = [d for d in way if abs(d[1]) < 1e-9]
        c.path([models._place(1.45 * d, **view)[0] for d in ring], closed=True, fill=tint(SHARED, 0.86), color=SHARED, width=0.6)
        shape(c, n, places=way, centre=centre, ends="F", bond=1.45, marks=marks, **view)
    c.text((2.75, 0.35), "$\\mathrm{PF_5}$: double pyramid", size="small")
    c.text((8.05, 0.35), "$\\mathrm{SF_6}$: octahedron", size="small")
