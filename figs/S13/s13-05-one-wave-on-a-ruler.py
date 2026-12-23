"""S13, Chapter 5, fig:fla-one-wave-on-a-ruler. What a wavelength is: three colours as waves over one ruler in nm."""

import math

from _s13 import page
from _s13_lines import Scale, colour

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-one-wave-on-a-ruler", size=(FULL, 2.75), kind="drawing", aspect="auto",
        alt="Three wavy lines, one under the other, over a ruler from 0 to 2000 nanometres. The blue wave repeats after 436 nanometres, the yellow one after 589 and the red one after 671. "
            "A double arrow over each shows the way from one crest to the next.")
def waves(c):
    page(c, FULL, 2.75)
    x0, x1 = 2.3, 13.1
    s = Scale(c, (x0, 1.15, x1, 6.4), 0, 2000)
    for i, (nm, name) in enumerate(((435.83, "blue"), (589.0, "yellow"), (670.78, "red"))):
        y = 5.6 - 1.75 * i
        ink = colour(nm) if name != "yellow" else "#D99A00"
        c.path([(s(v), y + 0.36 * math.cos(2 * math.pi * v / nm)) for v in range(0, 2001, 10)], color=ink, width=1.8)
        for v in (0, nm):
            c.segment((s(v), y + 0.38), (s(v), y + 0.72), color="muted", width=0.6)
        c.arrow((s(nm / 2), y + 0.62), (s(0), y + 0.62), color="ink", width=0.8)
        c.arrow((s(nm / 2), y + 0.62), (s(nm), y + 0.62), color="ink", width=0.8)
        c.label((s(nm / 2), y + 0.62), rf"{nm:.0f}\,\mathrm{{nm}}", pos="above", gap=1.5, size="footnotesize")
        c.text((x0 - 0.25, y), name, pos="left", gap=0)
    s.axis([0, 500, 1000, 1500, 2000], "length", "nm")
