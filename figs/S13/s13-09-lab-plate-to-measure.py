"""S13, Chapter 9, fig:mos-lab-plate-to-measure. The strong lines of ten strips at their true places on a scale: 1 mm is 0.002 nm.
The last strip is vanadium, and its name is left out."""

from _s13 import page
from _s13_09 import STRONG, SYMBOL, TEN

from chb.figlib import FULL, figure, tint

LEFT, RIGHT = 0.10, 0.35     # nm at the two edges
LONG = 12.96                 # the length of a strip in cm of the canvas: with the margin of the library it is 12.5 cm on the page (measured in the PDF)


@figure("s13-09-lab-plate-to-measure", size=(FULL, 3.3), kind="drawing",
        alt="Ten strips of the same length, one under the other. Each has one dark line. Nine strips have a name: Ca, Ti, Cr, Mn, Fe, Co, Ni, Cu and Zn. From strip to strip the line moves to the left. The last strip has a question mark, and its line stands a little to the left of that of titanium. Under the strips the left edge is marked 0.10 nanometres and the right edge 0.35.")
def strips(c):
    page(c, FULL, 3.3)
    x0, high, step = (2.54 * FULL - LONG) / 2, 0.46, 0.68
    for k, z in enumerate([z for z in TEN if z != 23] + [23]):
        y = 7.7 - step * k - (0.2 if z == 23 else 0)
        c.polygon([(x0, y), (x0 + LONG, y), (x0 + LONG, y + high), (x0, y + high)], color="muted", width=0.7, fill=tint("#6B7280", 0.93))
        x = x0 + LONG * (STRONG[z] - LEFT) / (RIGHT - LEFT)
        c.segment((x, y), (x, y + high), color="ink", width=1.3)
        c.label((x0 + 0.15, y + high / 2), "?" if z == 23 else rf"\mathrm{{{SYMBOL[z]}}}", pos="right", gap=0)
    y = 0.95
    c.arrow((x0 + LONG / 2, y), (x0, y), color="ink", width=0.8)
    c.arrow((x0 + LONG / 2, y), (x0 + LONG, y), color="ink", width=0.8)
    c.text((x0 + LONG / 2, y - 0.1), "0.25 nm from edge to edge", pos="below", gap=1)
    c.text((x0, y - 0.1), "0.10 nm", pos="below right", gap=1)
    c.text((x0 + LONG, y - 0.1), "0.35 nm", pos="below left", gap=1)
