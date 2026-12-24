"""P7, Chapter 4, fig:lay-what-the-dip-does-not-say. Measured, computed, open."""

from _p7 import STRUT, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure

ROWS = ((("a current", "in nanoamperes"), ("divided by speed and area:", "capacitance"), ("a leak that goes with", "the speed, as the layer?")),
        (("the voltage", "of the lowest place"), ("minus the ruler:", "zero charge at 0.29 V"), ("do hydrogen and OH", "shape the valley?")),
        (("the size for", "six amounts of salt"), ("against the cloud:", "slope 0.03, not 1"), ("weak pull on ions?", "water that reorders?")))


@figure("p7-04-what-the-dip-does-not-say", size=(FULL, 2.75), kind="map",
        alt="Three columns of boxes with the heads measured, computed and open. A current gives a capacitance, and it is open if a leak runs beside the layer that goes with the speed. The "
            "voltage of the lowest place gives the zero of charge at 0.29 volts, and it is open if hydrogen and OH shape the valley. The size for six amounts of salt gives a slope of 0.03 and not 1, and the reason is open.")
def says(c):
    page(c, FULL, 2.75)
    xs = (2.1, 6.73, 11.36)
    for x, head in zip(xs, ("measured", "computed", "open"), strict=True):
        c.text((x, 6.35), STRUT + r"\textbf{" + head + "}")
    for k, line in enumerate(ROWS):
        y = 5.25 - 1.95 * k
        b = [box(c, x, y, 3.85, 1.15, list(words), strong=j == 0) for j, (x, words) in enumerate(zip(xs, line, strict=True))]
        link(c, b[0], b[1])
        link(c, b[1], b[2])
