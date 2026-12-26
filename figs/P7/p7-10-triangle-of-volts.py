"""P7, Chapter 10, fig:duk-triangle-of-volts. The potential against the time."""

from _p7 import STRUT, page
from _p7_10 import names, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-10-triangle-of-volts", size=(FULL, 2.8), kind="graph",
        alt="The potential against the time from 0 to 8 seconds. A straight line climbs from minus 200 millivolts to plus 200 millivolts at 4 seconds, and a second one falls back to minus 200 at 8 seconds. "
            "A small triangle on the first line shows 100 millivolts in 1 second.")
def triangle(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 8), (-200, 200), box=(1.6, 1.25, 12.4, 6.0))
    f.axes("", "", "", "", xticks=range(9), yticks=(-200, -100, 0, 100, 200), over=0.12)
    names(c, f, "time, s", "potential past the middle, mV", down=0.85, up=0.25)
    zero(c, f)
    f.curve(([0, 4, 8], [-200, 200, -200]), color="accent", width=2.4)
    c.path([f(1, -100), f(2, -100), f(2, 0)], color="ink", width=1.0)
    c.text(f(1.5, -100), STRUT + "1 s", pos="below", gap=2)
    c.text(f(2, -50), STRUT + "100 mV", pos="right", gap=3)
    spot(c, f, 4, 200)
    c.text(f(4.15, 192), STRUT + "turn", pos="right", gap=4)
    c.text(f(2.35, 90), STRUT + "way there", pos="left", gap=3)
    c.text(f(5.65, 90), STRUT + "way back", pos="right", gap=3)
