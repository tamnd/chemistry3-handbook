"""M3, Chapter 11, Section 11.2. The time for heat to come out, against the thickness, for four metals."""

# names
from _m3 import CERAMIC, METAL, line, mark, page, powers, says, words

from chb.figlib import FULL, figure
# end

H = 2.9


@figure("m3-11-heat-out-of-a-drop", size=(FULL, H), kind="graph",
        alt="A graph with powers of ten on both sides. Four parallel lines rise from the lower left to the upper right. Aluminium lies lowest, then iron, then steel with 1 percent of carbon, then stainless steel. The bar of 10 mm and the drop of 50 micrometres are marked on the line of the steel.")
def draw(c):
    page(c, FULL, H)
    at = powers(c, (1.9, 1.35, 9.6, 6.3), (1e-5, 1e-1), (1e-7, 1e3), ((-5, "0.01 mm"), (-4, "0.1 mm"), (-3, "1 mm"), (-2, "10 mm"), (-1, "10 cm")),
                ((-6, "1 µs"), (-3, "1 ms"), (0, "1 s"), (3, "1000 s")), "thickness", "time")
    for name, d, colour, dash in (("aluminium", 9.7e-5, "#0F6868", "solid"), ("iron", 2.3e-5, METAL, "dashed"), ("steel with 1 \\% C", 1.17e-5, "ink", "solid"), ("stainless steel", 4.2e-6, CERAMIC, "solid")):
        line(c, at, [(1e-5, 2.5e-11 / d), (1e-1, 2.5e-3 / d)], colour=colour, dash=dash)
    for k, (name, colour, dash) in enumerate((("stainless steel", CERAMIC, "solid"), ("steel with 1 \\% C", "ink", "solid"), ("iron", METAL, "dashed"), ("aluminium", "#0F6868", "solid"))):
        y = 5.8 - 0.5 * k
        c.segment((10.25, y), (10.8, y), color=colour, width=1.8, dash=dash)
        words(c, 10.9, y, name, pos="right")
    for x, say in ((1e-2, "bar, 2.1 s"), (5e-5, "drop, 53 µs")):
        u, v = at(x, x * x / 4 / 1.17e-5)
        mark(c, u, v, r=0.09)
        c.segment((u + 0.12, v - 0.12), (u + 0.45, v - 0.45), width=0.7)
        words(c, u + 0.5, v - 0.58, say, pos="right")
    says(c, 13.35, 0.3, "computed from measured diffusivities")
