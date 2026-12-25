"""I2, Chapter 6, fig:spn-why-warm. The heat of the change against temperature times entropy."""

from _i2_06 import AIMS, BETWEEN, METAL, WRONG, frame, page, say, tint
from chb.figlib import FULL, figure


@figure("i2-06-why-warm-is-high", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A graph in kilojoules per mole against temperature from 0 to 400 kelvin. The heat of the change is a flat line at 22.2. Temperature times entropy climbs from 0 to 34.1. The lines cross at 260 kelvin: to the left low spin, to the "
            "right high spin.")
def why_warm_is_high(c):
    page(c, FULL, 2.4)
    g = frame(c, (0, 400), (0, 38), (1.3, 1.15, 9.3, 5.45))
    c.polygon([g(0, 0), g(260.3, 0), g(260.3, 38), g(0, 38)], fill=tint(BETWEEN, 0.9), color=None, width=0)
    c.polygon([g(260.3, 0), g(400, 0), g(400, 38), g(260.3, 38)], fill=tint(AIMS, 0.9), color=None, width=0)
    g.axes("", "", xticks=(0, 100, 200, 260, 300, 400), yticks=(0, 10, 20, 30), over=0.2, grid=False)
    g.curve(([0, 400], [22.2, 22.2]), color=METAL)
    g.curve(([0, 400], [0, 34.12]), color=WRONG)
    c.circle(g(260.3, 22.2), 0.1, fill="ink")
    say(c, 5.3, 0.3, "temperature in K", hue="muted")
    say(c, 1.3, 5.95, "kJ/mol", pos="right", hue="muted")
    say(c, 9.5, g(0, 22.2)[1], "heat of the change", pos="right", hue=METAL)
    c.label((9.5, g(0, 34.1)[1]), r"T\Delta S", pos="right", gap=0, color=WRONG)
    say(c, 10.2, g(0, 34.1)[1], "of the change", pos="right", hue=WRONG)
    say(c, g(125, 0)[0], g(0, 3.5)[1], "cold: low spin")
    say(c, g(332, 0)[0], g(0, 3.5)[1], "warm: high spin")
