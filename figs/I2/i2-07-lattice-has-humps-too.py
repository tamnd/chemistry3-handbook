"""I2, Chapter 7, fig:hmp-lattice. The heats that the gaseous ions give out when they make a solid chloride."""

from _i2_07 import d, frame, lattice, mark, page, row_axis, say
from chb.figlib import FULL, figure


@figure("i2-07-lattice-has-humps-too", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The heat given out when a gaseous two plus ion and two chloride ions make a solid, for ten metals: calcium 2230, titanium 2472, vanadium 2550, chromium 2557, manganese 2508, iron 2602, cobalt 2662, nickel 2743, copper 2782, zinc 2706 "
            "kJ/mol. No line is drawn.")
def lattice_humps(c):
    page(c, FULL, 3.0)
    g = frame(c, (-0.5, 10.5), (2200, 2850), (1.7, 1.35, 13.2, 7.0))
    for y in (2300, 2400, 2500, 2600, 2700, 2800):
        c.segment(g(-0.5, y), g(10.5, y), color="light", width=0.6)
    g.axes("", "", xticks=(), yticks=(2200, 2300, 2400, 2500, 2600, 2700, 2800), over=0.0, grid=False)
    row_axis(c, g, 1.35, 2200)
    for metal in ("Ca", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"):
        x, y = g(d(metal), lattice(metal))
        mark(c, (x, y), metal, 0.12)
        say(c, x, y + (0.4 if metal != "Mn" else -0.42), f"{lattice(metal):.0f}", small=True)
    say(c, g(1, 0)[0], 1.75, "none", small=True, hue="muted")
    say(c, 0.1, 7.35, "gaseous ions to the solid chloride, heat given out, in kJ/mol", pos="right", hue="muted")
    say(c, 0.1, 0.55, "d electrons", pos="right", hue="muted", small=True)
