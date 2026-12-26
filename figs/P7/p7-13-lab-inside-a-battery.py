"""P7, Chapter 13, fig:pwr-lab-inside-a-battery. One battery, one meter, one resistor with a free clip."""

from _p7 import METAL, STRUT, page, plate
from _p7_02 import dial
from _p7_13 import MARK, box

from chb.figlib import FULL, figure

COLOURS = "real"
RED = "#BE123C"


def clip(c, x, y, colour):
    """A clip at the end of a wire, its jaws to the left."""
    c.path([(x, y), (x + 0.55, y + 0.16), (x + 0.55, y - 0.16)], closed=True, color=colour, width=0.8, fill=colour, layer=MARK)


@figure("p7-13-lab-inside-a-battery", size=(FULL, 2.8), kind="apparatus",
        alt="A battery lies in a holder. Above it a meter is joined to both ends, red to plus and black to minus. Below it a resistor is joined to the minus pole. A second wire goes from the resistor to a clip that lies free close to the plus pole. The words at the clip: touch for five seconds, then off.")
def battery(c):
    page(c, FULL, 2.8)
    y = 3.4
    box(c, 3.2, y - 0.62, 9.2, y + 0.62, colour="muted", fill="#EEF0F3", width=0.8)
    plate(c, 3.75, y - 0.42, 8.3, y + 0.42, "#D9A441")
    plate(c, 8.3, y - 0.17, 8.5, y + 0.17, METAL)
    c.text((8.0, y), "$+$")
    c.text((4.05, y), "$-$")
    c.text((6.0, y), STRUT + "alkaline 1.5 V")
    left, right = 3.45, 8.75
    for x in (left, right):
        plate(c, x - 0.05, y - 0.35, x + 0.05, y + 0.35, METAL)
    c.segment((left, y), (3.75, y), width=1.6, color=METAL)
    c.segment((8.5, y), (right, y), width=1.6, color=METAL)
    # the meter
    c.path([(left, y + 0.35), (left, 6.0), (5.7, 6.0)], width=1.1)
    c.path([(right, y + 0.35), (right, 6.0), (6.6, 6.0)], width=1.1, color=RED)
    dial(c, 6.15, 6.0, "", 0.45)
    c.text((3.25, 5.2), STRUT + "stays on", pos="left", gap=2)
    # the resistor
    c.path([(left, y - 0.35), (left, 1.2), (5.5, 1.2)], width=1.1)
    box(c, 5.5, 0.95, 6.8, 1.45, fill="#E7D7B8", layer=MARK)
    for k, colour in enumerate(("#7A4A1E", "#111827", "#7A4A1E")):
        box(c, 5.75 + 0.25 * k, 0.95, 5.85 + 0.25 * k, 1.45, colour=None, fill=colour, layer=MARK)
    c.path([(6.8, 1.2), (10.4, 1.2), (10.4, 2.35), (10.0, 2.35)], width=1.1, color="#1D4ED8")
    clip(c, 9.45, 2.35, "#1D4ED8")
    c.arrow((9.3, 2.5), (8.85, 2.95), width=1.2, layer=MARK)
    c.text((6.15, 0.9), STRUT + "resistor", pos="below", gap=1)
    c.text((10.65, 2.6), STRUT + "touch for five", pos="right", gap=0)
    c.text((10.65, 2.1), STRUT + "seconds, then off", pos="right", gap=0)
