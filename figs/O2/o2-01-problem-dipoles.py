"""O2, Chapter 1, fig:mov-problem-dipoles. The charge q/e of the model with two points against the dipole moment, for 1.21 angstroms; the dots are for the reader."""

from _o2 import page
from _o2_01 import say

from chb.figlib import FULL, figure

H = 2.7
X0, Y0, SX, SY = 1.6, 1.25, 2.55, 6.6          # the corner of the axes, and centimetres for 1 D and for a charge of 1
D = 1.21


@figure("o2-01-problem-dipoles", size=(FULL, H), aspect="auto", kind="graph",
        alt="A diagram with the dipole moment from 0 to 4 debye across and the charge q/e from 0 to 0.8 upward. A straight line goes through the origin and reaches 0.69 at 4 debye. There are no dots.")
def dipoles(c):
    page(c, FULL, H)
    for v in range(0, 5):
        x = X0 + SX * v
        c.segment((x, Y0), (x, Y0 + 0.8 * SY), color="light", width=0.7)
        say(c, x, Y0 - 0.32, str(v))
    for k in range(0, 5):
        y = Y0 + 0.2 * k * SY
        c.segment((X0, y), (X0 + 4 * SX, y), color="light", width=0.7)
        say(c, X0 - 0.15, y, f"{0.2 * k:.1f}", pos="left")
    c.segment((X0, Y0), (X0 + 4 * SX, Y0), color="ink", width=1.0)
    c.segment((X0, Y0), (X0, Y0 + 0.8 * SY), color="ink", width=1.0)
    c.segment((X0, Y0), (X0 + 4 * SX, Y0 + SY * 4 / (4.80 * D)), color="#0F6868", width=1.4)
    say(c, X0 + 2 * SX, 0.35, "dipole moment in D")
    c.label((X0, Y0 + 0.8 * SY + 0.12), "q/e", pos="above")
    say(c, X0 + 2.45 * SX, Y0 + 0.30 * SY, "two points, 1.21 Å apart", "#0F6868", "right")
