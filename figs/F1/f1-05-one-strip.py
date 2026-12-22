"""F1, Chapter 5, fig:are-one-strip. Two strips of ten kelvin under the heat capacity of ice."""

from _f1_05 import AREA, CURVE, ICE, cp

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-one-strip", size=(WIDE, 2.7), kind="graph",
        alt="The heat capacity of ice against the temperature with two upright strips of ten kelvin. The strip from 70 to 80 kelvin "
            "is 11.2 joules per kelvin high and has 112 joules. The strip from 260 to 270 kelvin is 36.0 joules per kelvin high "
            "and has 360 joules.")
def one_strip(c):
    f = ph.Frame(c, (0, 280), (0, 42), box=(0, 0, 12, 6.2))
    for t, words in ((70, "112 J"), (260, "360 J")):
        h = cp(t)
        assert f"{10 * h:.0f} J" == words
        c.polygon([f(t, 0), f(t + 10, 0), f(t + 10, h), f(t, h)], fill=tint(AREA, 0.45), color=AREA, width=0.9)
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250), yticks=(0, 10, 20, 30, 40), over=0.3)
    c.path([f(t, h) for t, h in ICE], color=CURVE, width=1.6)
    c.text(f(83, 5.5), "11.2 J/K times 10 K: 112 J", pos="right", color=AREA, gap=0)
    c.text(f(252, 15.5), "36.0 J/K times 10 K: 360 J", pos="left", color=AREA, gap=0)
    c.text((0.1, 6.8), "heat capacity (J/K)", pos="right", gap=0)
    c.text((12, -1.25), "temperature (K)", pos="left", gap=0)
