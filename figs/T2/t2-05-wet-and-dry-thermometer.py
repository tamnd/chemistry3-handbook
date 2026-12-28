"""T2, Chapter 5, fig:cnv-wet-and-dry-thermometer. A dry and a wet thermometer in the same wind."""

from _t2 import GREY, HEAT, MOLECULES, WATER, flux, words
from _t2_05 import FILL, page, rect, stream, thermometer, wet

from chb.figlib import FULL, figure

assert round(wet(25, 0.5), 1) == 17.6


@figure("t2-05-wet-and-dry-thermometer", size=(FULL, 3.0), kind="apparatus",
        alt="Two thermometers hang from a bar in a wind from the left. The left one is dry and shows 25 degrees. The bulb of the right one "
            "has a wet cloth that hangs into a small cup. It shows 17.6 degrees. Wavy arrows go into the cloth, and dotted arrows leave it.")
def views(c):
    page(c, FULL, 3.0)
    c.segment((3.2, 7.1), (10.0, 7.1), color=GREY, width=3.0)
    for x, t, cloth in ((4.6, 25.0, False), (8.0, 17.6, True)):
        c.segment((x, 7.1), (x, 6.6), color=GREY, width=1.0)
        thermometer(c, x, 2.9, 3.7, (t - 5) / 30, cloth=cloth)
        words(c, x + 0.4, 2.9 + 0.25 + (t - 5) / 30 * 3.3, f"{t:g} °C", pos="right", colour=HEAT)
    # the cup and the end of the cloth
    c.path([(7.93, 2.65), (7.93, 1.35)], color=WATER, width=4.0)
    rect(c, 7.35, 1.0, 8.65, 1.6, colour=None, fill=WATER, k=0.6, width=0, layer=FILL)
    c.path([(7.35, 1.95), (7.35, 1.0), (8.65, 1.0), (8.65, 1.95)], color="ink", width=1.3)
    for y in (6.0, 4.9, 3.8, 2.7):
        stream(c, (0.5, y), (2.4, y), width=1.2, colour="mutedtext")
    words(c, 1.45, 6.5, "wind", colour="mutedtext")
    words(c, 4.6, 2.2, "dry")
    flux(c, (6.1, 3.35), (7.65, 3.1), "heat", width=1.3)
    flux(c, (6.1, 2.45), (7.65, 2.75), "heat", width=1.3)
    flux(c, (8.35, 3.1), (9.9, 3.5), "molecules")
    flux(c, (8.35, 2.8), (9.9, 2.8), "molecules")
    flux(c, (8.35, 2.5), (9.9, 2.1), "molecules")
    words(c, 6.05, 1.85, ["heat", "comes in"], colour=HEAT)
    words(c, 10.1, 2.8, ["vapour goes off", "and takes heat along"], pos="right", colour=MOLECULES)
    words(c, 8.9, 1.25, "water for the cloth", pos="right", colour=WATER)
