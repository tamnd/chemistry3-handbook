"""P6, Chapter 8, fig:qui-theta-table. The Debye temperatures of eleven solids, and what they predict for 200 kelvin."""

from _p6_08 import EDGE_OF, FULL, GREY, HEAT, MEASURED, SMALL, TEN, THREE_R, WAY, debye, page, rect, words

from chb.figlib import figure

NAMES = {
    "Pb": "lead",
    "KCl": "KCl",
    "NaCl": "NaCl",
    "W": "tungsten",
    "Cu": "copper",
    "Mg": "magnesium",
    "Al": "aluminium",
    "Fe": "iron",
    "Si": "silicon",
    "Be": "beryllium",
    "B": "boron",
}


@figure("p6-08-theta-of-ten-solids", size=(FULL, 3.3), kind="graph",
        alt="Eleven solids from lead with 65 kelvin to boron with 1215. A bar shows the measured heat at 200 kelvin and a mark the heat from"
        " all tones. The marks lie within 1.6 of the ends of the bars.")
def f(c):
    page(c, FULL, 3.3)
    x0, k = 4.6, 8.2 / 27
    words(c, 2.6, 7.9, "$\\theta_\\mathrm{D}$ in K", pos="center", color=WAY)
    words(c, x0, 7.9, "heat at 200 K in J/(K mol)", pos="right")
    for v in range(0, 26, 5):
        c.segment((x0 + k * v, 0.95), (x0 + k * v, 7.5), color=GREY, width=0.4)
        words(c, x0 + k * v, 0.6, str(v), size=SMALL)
    c.segment((x0 + k * THREE_R, 0.95), (x0 + k * THREE_R, 7.5), color=GREY, width=1.2, dash="dashed")
    for i, s in enumerate((*TEN, "B")):
        y = 7.15 - 0.59 * i
        seen, told = HEAT[s][200.0], debye(EDGE_OF[s], 200)
        assert abs(seen - told) < 1.6, (s, seen, told)
        words(c, 0.3, y, NAMES[s], pos="right")
        words(c, 2.95, y, f"{EDGE_OF[s]:.0f}", pos="left", color=WAY)
        rect(c, x0, y - 0.17, x0 + k * seen, y + 0.17, color=MEASURED, fill=GREY, k=0.5, width=0.6)
        c.segment((x0 + k * told, y - 0.25), (x0 + k * told, y + 0.25), color=WAY, width=2.6)
    assert f"{debye(EDGE_OF['Si'], 200):.1f} {HEAT['Si'][200.0]:.1f}" == "17.1 15.6"
