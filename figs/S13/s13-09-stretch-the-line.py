"""S13, Chapter 9, fig:mos-stretch-the-line. From a place to the line, to a wavelength, to a spot on the plate, for place 21.
The still picture of interactive/stretch-the-line."""

from _s13 import page
from _s13_09 import RED, STRONG, TEAL, TEN, on_line, root, wave
from _s13_lines import Scale

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s13-09-stretch-the-line", size=(FULL, 3.4), kind="graph",
        alt="Above, Moseley's straight line over the places 19 to 31. A dashed line goes up from place 21 to the line and then to the left to the root 0.992. Below, a strip with wavelengths from 0.13 to 0.36 nanometres: grey lines for the ten measured metals, and a red line at 0.305 for place 21.")
def ways(c):
    page(c, FULL, 3.4)
    z = 21
    f = ph.Frame(c, (19, 31), (0.85, 1.5), box=(1.2, 3.35, 2.54 * FULL - 1.2, 7.75))
    f.axes("Z", r"\sqrt{f}", xticks=range(20, 31), yticks=(0.9, 1.1, 1.3, 1.5))
    c.segment(f(19, on_line(19)), f(31, on_line(31)), color=TEAL, width=1.2)
    for k in TEN:
        f.point(k, root(STRONG[k]), color=TEAL, r=1.8)
    c.segment(f(z, 0.85), f(z, on_line(z)), color=RED, width=1.1, dash="dashed")
    c.arrow(f(z, on_line(z)), f(19, on_line(z)), color=RED, width=1.1, dash="dashed")
    f.point(z, on_line(z), color=RED, r=2.8)
    c.text(f(21.3, on_line(z) - 0.02), f"root {on_line(z):.3f}", pos="right", color=RED)
    plate = Scale(c, (1.2, 1.3, 2.54 * FULL - 1.2, 2.0), 0.13, 0.36)
    x0, y0, x1, y1 = plate.box
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=0.8, fill="white")
    for k in TEN:
        plate.line(STRONG[k], "", 1.0, "muted")
    plate.line(wave(z), "", 2.8, RED)
    c.text((plate(wave(z)), y1), f"{wave(z):.3f} nm", pos="above", color=RED, gap=1)
    plate.axis([0.15, 0.20, 0.25, 0.30, 0.35], "wavelength", "nm", ["0.15", "0.20", "0.25", "0.30", "0.35"])
