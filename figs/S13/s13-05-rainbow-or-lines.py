"""S13, Chapter 5, fig:fla-rainbow-or-lines. A hot wire and a sodium lamp on the same ruler: a solid gives all colours and a thin gas gives lines."""

from _s13 import page
from _s13_05 import strip
from _s13_lines import Scale

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-rainbow-or-lines", size=(FULL, 1.75), kind="spectrum", aspect="auto",
        alt="Two strips over one axis from 390 to 720 nanometres. The upper strip, a lamp with a hot wire, has all colours without a gap. The lower strip, a sodium lamp, is dark with one thin yellow line at 589.")
def two(c):
    page(c, FULL, 1.75)
    x0, x1 = 3.1, 13.1
    Scale(c, (x0, 2.95, x1, 4.1), 390, 720).band(390, 720)
    s = strip(c, x0, x1, 1.2, 1.15, "Na")
    s.axis(range(400, 701, 50), "wavelength", "nm")
    c.label((s(589.3), 2.35), "589", pos="above", size="footnotesize", gap=1.5, tick=True)
    c.text((x0 - 0.25, 3.52), "a hot wire", pos="left", gap=0)
    c.text((x0 - 0.25, 1.77), "a sodium lamp", pos="left", gap=0)
