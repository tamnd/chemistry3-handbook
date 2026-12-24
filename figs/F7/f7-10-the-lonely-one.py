"""F7, Chapter 10, fig:cmb-lonely-one. The orbital 1b1 of water across the plane of the molecule."""

from _f7_10 import MIRROR, WATER, frame, page, paint, plane, spot3, water_cloud

from chb.figlib import WIDE, figure


@figure("f7-10-the-lonely-one", size=(WIDE, 2.2), kind="orbital",
        alt="Water in space. A see-through plane contains the three atoms. The p cloud of the oxygen atom stands across this plane, plus in front of it and minus behind it. At the hydrogen atoms there is nothing. Beside it stand two prices: 12.6 electronvolts in water and 13.6 in the free oxygen atom.")
def lonely(c):
    page(c, WIDE, 2.2)
    v = (42, 18, 1.55, (3.6, 3.0))
    paint([*plane(c, (0, 0, 1), *v[:3], v[3], half=1.35, up=(0, 1, 0)), *frame(c, v, WATER), *water_cloud(c, v, "1b1", size="")])
    p = spot3((0, 1.35, 1.35), v)[0]
    c.text((p[0] + 0.15, p[1] - 0.2), "the plane of the molecule", pos="right", gap=0, size="small", color=MIRROR)
    c.text((8.6, 2.7), "in water: 12.6 eV", size="small")
    c.text((8.6, 2.2), "in the free atom: 13.6 eV", size="small")
