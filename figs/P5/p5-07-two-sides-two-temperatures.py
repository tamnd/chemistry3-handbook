"""P5, Chapter 7, fig:ram-two-temperatures. The two sides of an invented substance at 298 K and at 600 K."""

from _p5 import GREY, STRUT, page, says
from _p5_07 import GREEN, MINUS, Axis, more_energy
from _p5_07_sample import curve

from chb.figlib import figure


@figure("p5-07-two-sides-two-temperatures", size=(5.3, 3.1), kind="spectrum",
        alt="Two computed spectra, one above the other, with shifts from minus 550 on the left to 550 on the right and a grey bar for the lamp in the middle. At 298 K the three lines on the right are strong, and on the left they are 0.38, 0.25 and 0.13 of them. At 600 K all lines are higher and the left ones have grown much more.")
def two(c):
    page(c, 5.3, 3.1)
    a = Axis(c, 1.4, 12.9, -550, 550, 1.3)
    for y, T in ((4.4, 298), (1.3, 600)):
        c.segment((1.4, y), (12.9, y), color="light", width=0.7)
        c.polygon([(a(-9), y), (a(9), y), (a(9), y + 2.7), (a(-9), y + 2.7)], fill=GREY, color=None)
        for left, right in ((-550, -60), (60, 550)):
            c.path([(a(x), y + 1.15 * curve(x, T, GREEN)) for x in range(left, right + 1, 2)], width=1.2)
        c.text((1.4, y + 2.35), STRUT + f"{T} K", pos="right", gap=0)
    a.draw((-460, -310, -220, 0, 220, 310, 460), "Raman shift in cm$^{-1}$", names=(f"{MINUS}460", f"{MINUS}310", f"{MINUS}220", "0", "220", "310", "460"))
    more_energy(c, 1.4, 0.55)
    says(c, 13.2, 0.3, "computed, invented steps")
