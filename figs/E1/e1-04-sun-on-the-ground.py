"""E1, Chapter 4, fig:sun-ground. Sunlight between 280 and 420 nm, above the air and on the ground."""

import csv

from _e1_04 import GREY, SUNLINE, UVA, UVB, lines, page, quad, say, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

with open("data/E1/sun-and-redness/extract/light.csv", encoding="utf-8") as g:
    ROWS = [(int(r["wavelength_nm"]), float(r["space_W_m2_nm"]), float(r["ground_W_m2_nm"])) for r in csv.DictReader(g)]
AT = {w: b / a for w, a, b in ROWS}
assert round(1 / AT[300], -1) == 450 and round(AT[350], 2) == 0.52 and round(AT[400], 2) == 0.66


@figure("e1-04-sun-on-the-ground", size=(FULL, 2.6), kind="graph",
        alt="The power of sunlight against the wavelength from 280 to 420 nm. Above the air it begins at 280 nm. On the ground almost nothing arrives below 300 nm, half arrives at 350 nm, "
            "and two thirds arrive at 400 nm.")
def onground(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (280, 420), (0, 2.0), box=(1.2, 0.95, 9.9, 5.6))
    for a, b, colour in ((290, 320, UVB), (320, 400, UVA)):
        quad(c, f(a, 0)[0], f(0, 0)[1], f(b, 0)[0], f(0, 2.0)[1], fill=tint(colour, 0.87), layer=BACK)
    f.axes("", "", xticks=(280, 300, 320, 340, 360, 380, 400, 420), yticks=(0, 0.5, 1, 1.5, 2))
    say(c, 5.5, 0.25, "wavelength in nm")
    say(c, 0.4, 6.15, "watts on a square metre, for each nanometre", pos="right")
    c.path([f(w, min(a, 2)) for w, a, _ in ROWS], color=GREY, width=1.0)
    c.path([f(w, b) for w, _, b in ROWS], color=SUNLINE, width=2.0)
    say(c, f(305, 0)[0], f(0, 1.85)[1], "UVB", UVB)
    say(c, f(342, 0)[0], f(0, 1.85)[1], "UVA", UVA)
    lines(c, 10.25, 5.3, ("thin line:", "above the air"), colour="mutedtext", pos="right")
    lines(c, 10.25, 4.1, ("thick line:", "on the ground"), colour=SUNLINE, pos="right")
    lines(c, 10.25, 2.9, ("There arrives", "at 300 nm 1 of 450,", "at 350 nm 1 of 2,", "at 400 nm 2 of 3."), pos="right")
