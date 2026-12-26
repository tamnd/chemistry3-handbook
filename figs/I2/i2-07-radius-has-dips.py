"""I2, Chapter 7, fig:hmp-radius. The radii of the 2+ ions along the row."""

from _i2_07 import METAL, RADIUS, d, frame, mark, page, row_axis, say
from chb.figlib import FULL, figure


@figure("i2-07-radius-has-dips", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Radii of two plus ions with six neighbours in pm: calcium 100, titanium 86, vanadium 79, chromium 80, manganese 83, iron 78, cobalt 74.5, nickel 69, copper 73, zinc 74. A broken line joins calcium, manganese and zinc. The other points "
            "lie below it, lowest at vanadium and nickel.")
def radius_has_dips(c):
    page(c, FULL, 2.7)
    g = frame(c, (-0.5, 10.5), (64, 104), (1.4, 1.35, 13.2, 6.2))
    for y in (70, 80, 90, 100):
        c.segment(g(-0.5, y), g(10.5, y), color="light", width=0.6)
    g.axes("", "", xticks=(), yticks=(70, 80, 90, 100), over=0.0, grid=False)
    row_axis(c, g, 1.35, 64)
    c.path([g(0, 100), g(5, 83), g(10, 74)], color=METAL, width=1.2, dash="dashed")
    for metal in ("Ca", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"):
        x, y = g(d(metal), RADIUS[metal])
        mark(c, (x, y), metal, 0.12)
        say(c, x, y + (0.4 if metal in ("Ca", "Mn", "Zn") else -0.4), f"{RADIUS[metal]:g}", small=True)
    say(c, 0.1, 6.55, "radius of the 2+ ion with six neighbours, in pm", pos="right", hue="muted")
    say(c, 0.1, 0.55, "d electrons", pos="right", hue="muted", small=True)
