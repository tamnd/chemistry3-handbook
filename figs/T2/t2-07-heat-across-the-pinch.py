"""T2, Chapter 7, fig:hxr-heat-across-the-pinch. The account of the two halves without and with heat across the pinch."""

from _t2_07 import COLD, FULL, GREY, HEAT, box, figure, flux, page, words


@figure("t2-07-heat-across-the-pinch", size=(FULL, 3.1), kind="drawing",
        alt="Two pairs of boxes. Left: 35 kilowatts go into the upper half from the heater, nothing goes across the pinch, and 105 kilowatts leave the lower half to the cooler. "
            "Right: 45 kilowatts go in, 10 go across, and 115 leave.")
def views(c):
    page(c, FULL, 3.1)
    for x, title, over in ((3.4, "at its best", 0), (10.2, "10 kW go across", 10)):
        words(c, x, 7.5, title)
        box(c, x, 5.2, 4.6, 1.0, "above the pinch: needs heat", colour=HEAT)
        box(c, x, 2.6, 4.6, 1.0, "below the pinch: has too much", colour=COLD)
        flux(c, (x, 6.9), (x, 5.75), "heat", width=1.4 + 0.02 * over)
        flux(c, (x, 2.05), (x, 0.8), "heat", width=1.8)
        words(c, x + 0.3, 6.4, f"buy {35 + over} kW of heat", pos="right")
        words(c, x + 0.3, 1.4, f"cool away {105 + over} kW", pos="right")
        c.segment((x - 2.6, 3.9), (x + 2.6, 3.9), color=GREY, width=1.0, dash="dashed")
        if over:
            flux(c, (x - 1.0, 4.65), (x - 1.0, 3.15), "heat", width=1.6)
            words(c, x - 0.7, 4.2, "10 kW", pos="right", colour=HEAT)
        else:
            words(c, x, 4.2, "nothing", colour="mutedtext")
    words(c, 6.8, 3.9, "pinch", colour="mutedtext")
