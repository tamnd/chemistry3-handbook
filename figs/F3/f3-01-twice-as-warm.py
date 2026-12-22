"""F3, Chapter 1, fig:val-twice-as-warm. Water at 10 and at 20 degrees Celsius as two bars from the zero of the kelvin."""

from _f3_01 import LATER, MEAN, READ, tint

from chb.figlib import WIDE, figure

LOW, HIGH, ICE = 283.15, 293.15, 273.15
assert f"{HIGH / LOW:.3f}" == "1.035"


@figure("f3-01-twice-as-warm", size=(WIDE, 1.95), kind="drawing",
        alt="Two long bars that start at zero kelvin. The one for 10 degrees Celsius ends at 283 kelvin and the one for 20 degrees at "
            "293 kelvin, so they are nearly equal. A dashed line at 273 kelvin marks the zero of the Celsius scale, and the two "
            "small ends to its right have lengths of 10 and 20.")
def twice_as_warm(c):
    k = 10 / 300
    for y, t, name in ((1.5, LOW, "10 °C"), (0, HIGH, "20 °C")):
        c.polygon([(0, y), (ICE * k, y), (ICE * k, y + 0.9), (0, y + 0.9)], color=READ, width=0.8, fill=tint(READ, 0.75))
        c.polygon([(ICE * k, y), (t * k, y), (t * k, y + 0.9), (ICE * k, y + 0.9)], color=MEAN, width=0.8, fill=tint(MEAN, 0.4))
        c.text((-0.2, y + 0.45), name, pos="left", gap=0)
        c.text((10.0, y + 0.45), f"{t:.0f} K", pos="right", gap=0)
    c.segment((ICE * k, -0.35), (ICE * k, 2.8), color=LATER, width=0.8, dash="dashed")
    c.text((ICE * k, 3.05), "0 °C", pos="center", color=LATER)
    c.segment((0, -0.35), (0, 2.8), width=0.8)
    c.text((0, 3.05), "0 K", pos="center")
