"""I2, Chapter 7, fig:hmp-eight. The heats of eight ions going into water."""

from _i2_07 import EIGHT, d, frame, given, page, points, row_axis, say
from chb.figlib import FULL, figure


@figure("i2-07-eight-points", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of the heat that a two plus ion gives out in water, against the row of metals from calcium with 0 to zinc with 10 d electrons: calcium 2469, chromium 2797, manganese 2740, iron 2841, cobalt 2900, nickel 2984, copper 2989, zinc "
            "2937 kJ/mol. Scandium, titanium and vanadium have no point.")
def eight_points(c):
    page(c, FULL, 3.0)
    g = frame(c, (-0.5, 10.5), (2400, 3080), (1.7, 1.35, 13.2, 7.0))
    g.axes("", "", xticks=(), yticks=(2400, 2500, 2600, 2700, 2800, 2900, 3000), over=0.0, grid=False)
    for y in (2500, 2600, 2700, 2800, 2900, 3000):
        c.segment(g(-0.5, y), g(10.5, y), color="light", width=0.6)
    row_axis(c, g, 1.35, 2400)
    points(c, g)
    for metal in EIGHT:
        x, y = g(d(metal), given(metal))
        say(c, x, y + (0.4 if metal != "Mn" else -0.42), f"{given(metal):.0f}", small=True)
    for n in (1, 2, 3):
        say(c, g(n, 0)[0], 1.75, "none", small=True, hue="muted")
    say(c, 0.1, 7.35, "heat given out, in kJ/mol", pos="right", hue="muted")
    say(c, 0.1, 0.55, "d electrons", pos="right", hue="muted", small=True)
