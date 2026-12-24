"""B1, Chapter 5, fig:fld-lab-plot. The empty plot of the data lab: 1 cm is 10 residues and 10 degrees."""

from _b1 import STRUT, page
from chb.figlib import WIDE, figure


@figure("b1-05-lab-melt-by-hand", size=(WIDE, 2.55), kind="graph",
        alt="An empty plot on squares. To the right: residues in the loop, from 0 to 70 in steps of 10. Upwards: how far the melting temperature fell, in degrees, from 0 to 40 in steps of 10.")
def draw(c):
    page(c, WIDE, 2.55)
    x0, y0, s = 2.1, 1.45, 1.0 / 0.85                    # printed at 0.85 of its size, so that a square is 1 cm
    for k in range(8):
        c.segment((x0 + s * k, y0), (x0 + s * k, y0 + 4 * s), color="ink" if k == 0 else "light", width=1.0 if k == 0 else 0.7)
        c.text((x0 + s * k, y0), str(10 * k), pos="below", gap=4)
    for k in range(5):
        c.segment((x0, y0 + s * k), (x0 + 7 * s, y0 + s * k), color="ink" if k == 0 else "light", width=1.0 if k == 0 else 0.7)
        c.text((x0, y0 + s * k), str(10 * k), pos="left", gap=4)
    c.text((x0 + 3.5 * s, 0.55), STRUT + "residues in the loop", color="mutedtext")
    for k, w in enumerate(("fall of", "$T_\\mathrm{m}$,", "degrees")):
        c.text((0.85, y0 + 2 * s + 0.5 - 0.5 * k), w if "$" in w else STRUT + w, color="mutedtext")
