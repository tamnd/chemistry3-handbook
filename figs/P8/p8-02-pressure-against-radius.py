import math

from _p8 import EDGE, GREY, REPEL, STRUT, dot, page
from _p8_curve import FILM, beside, tension, under

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

AIR = 101325.0


@figure("p8-02-pressure-against-radius", size=(FULL, 3.4), kind="graph",
        alt="Two straight lines that fall on axes in powers of ten, radius from 10 nanometres to 10 centimetres, pressure from 1 "
            "pascal to 100 megapascals. The line for water lies above the line for a soap bubble. Water crosses the dashed line of the air pressure at 1.4 micrometres. "
            "Points: water of 10 nanometres 144 bar, 1 micrometre 1.44 bar, soap bubble of 1 centimetre 10 pascals.")
def pressure(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (-8, -1), (0, 8), box=(2.0, 1.45, 12.9, 8.2))
    f.axes("", "", xticks=range(-8, 0), xticklabels=[""] * 8,
           yticks=[0, 2, 3, 4, 5, 6, 8], yticklabels=[""] * 7, grid=True)
    under(c, f, range(-8, 0), ["10 nm", "100 nm", "1 µm", "10 µm", "0.1 mm", "1 mm", "1 cm", "10 cm"], 0)
    beside(c, f, [0, 2, 3, 4, 5, 6, 8], ["1 Pa", "100 Pa", "1 kPa", "10 kPa", "1 bar", "10 bar", "1000 bar"], -8)
    for k, g, ink, lo, hi, name, at in ((2, tension(25), EDGE, -8, -2.0, "drop, or bubble in water", -5.4), (4, FILM, REPEL, -6, -1, "soap bubble in air", -4.6)):
        f.curve(([lo, hi], [math.log10(k * g) - lo, math.log10(k * g) - hi]), color=ink, width=2.0)
        if k == 2:
            c.text(f(at, math.log10(k * g) - at), STRUT + name, pos="right", gap=9, color=ink)
        else:
            c.text(f(-3.3, 0.75), STRUT + name, pos="left", gap=3, color=ink)
            c.segment(f(-3.3, 0.75), f(-2.0, math.log10(4 * FILM) + 2.0), color="muted", width=0.5)
    c.segment(f(-8, math.log10(AIR)), f(-1, math.log10(AIR)), color=GREY, width=1.0, dash="dashed")
    c.text(f(-1, math.log10(AIR)), STRUT + "pressure of the air", pos="above left", gap=2, color=GREY)
    for x, k, g, ink in ((-8, 2, tension(25), EDGE), (-6, 2, tension(25), EDGE), (-2, 4, FILM, REPEL)):
        dot(c, f(x, math.log10(k * g) - x), ink, 0.1)
    c.text(f(-8, math.log10(2 * tension(25)) + 8), "144 bar", pos="right", gap=6)
    c.text(f(-6, math.log10(2 * tension(25)) + 6), "1.44 bar", pos="below left", gap=4)
    c.text(f(-2, math.log10(4 * FILM) + 2), "10 Pa", pos="above right", gap=4)
    c.text(f(-4.5, 0) - (0, 1.0), STRUT + "radius")
    c.text(f(-8, 8) + (0, 0.35), STRUT + "extra pressure", pos="right", gap=0)
