"""P2, Chapter 11, fig:ele-clock-as-redox. The iodine of the clock carries electrons from vitamin C to peroxide."""

import math

from _p2_11 import ELECTRON, electron

from chb.figlib import BACK, FULL, MARK, figure, tint
from chb.figlib import chem as ch


def turn(c, x, y0, y1, bulge, colour="ink"):
    """An arrow that goes down beside the road of the electrons, with a belly to one side."""
    pts = [(x + bulge * math.sin(math.pi * t / 20), y0 + (y1 - y0) * t / 20) for t in range(21)]
    c.path(pts, color=colour, width=1.1, arrow="->", smooth=True)


@figure("p2-11-clock-as-redox", size=(FULL, 2.45), kind="mechanism",
        alt="Three pairs of substances side by side. On the left vitamin C becomes dehydroascorbic acid and two "
            "hydrogen ions. In the middle iodine becomes two iodide ions, and two iodide ions become iodine again, in a "
            "ring. On the right peroxide with two hydrogen ions becomes two water molecules. Two electrons go from the "
            "left pair to the middle in the fast step, and two go from the middle to the right pair in the slow step.")
def clock(c):
    ch.conserved({"C6H8O6": 1, "I2": 1}, {"C6H6O6": 1, "H+": 2, "I-": 2})
    ch.conserved({"H2O2": 1, "I-": 2, "H+": 2}, {"I2": 1, "H2O": 2})
    top, bottom, m = 3.3, 0.3, 1.8
    c.label((0, top), r"\mathrm{C_6H_8O_6}", pos="center")
    c.text((0, top + 0.55), "vitamin C", color="muted")
    c.label((0, bottom), r"\mathrm{C_6H_6O_6} + 2\,\mathrm{H^+}", pos="center")
    turn(c, 0, top - 0.4, bottom + 0.4, 0.55)
    c.path([(3.75, 0), (6.45, 0), (6.45, 3.6), (3.75, 3.6)], closed=True, color=None, fill=tint("muted", 0.9), layer=BACK)
    c.label((5.1, top), r"\mathrm{I_2}", pos="center")
    c.label((5.1, bottom), r"2\,\mathrm{I^-}", pos="center")
    turn(c, 4.85, top - 0.4, bottom + 0.4, -0.55)
    turn(c, 5.35, bottom + 0.4, top - 0.4, 0.55)
    c.text((5.1, top + 0.75), "the ferry", color="muted")
    c.label((10.2, top), r"\mathrm{H_2O_2} + 2\,\mathrm{H^+}", pos="center")
    c.text((10.2, top + 0.55), "peroxide", color="muted")
    c.label((10.2, bottom), r"2\,\mathrm{H_2O}", pos="center")
    turn(c, 10.2, top - 0.4, bottom + 0.4, -0.55)
    for x0, x1, words in ((0.8, 4.05, "fast"), (6.15, 9.4, "slow")):
        c.arrow((x0, m), (x1, m), color=ELECTRON, width=1.2)
        for k in (-1, 1):
            electron(c, ((x0 + x1) / 2 + 0.24 * k - 0.15, m), 0.19)
        c.text(((x0 + x1) / 2 - 0.15, m - 0.55), words)
        c.label(((x0 + x1) / 2 - 0.15, m + 0.5), r"2\,\mathrm{e}^-", pos="center", color=ELECTRON)
    assert MARK
