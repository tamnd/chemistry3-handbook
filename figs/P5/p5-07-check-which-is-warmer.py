"""P5, Chapter 7, fig:ram-check-warmer. One invented substance in three samples, without the temperatures."""

from _p5 import GREY, STRUT, page, says
from _p5_07 import GREEN, MINUS, Axis
from _p5_07_sample import curve

from chb.figlib import figure

SAMPLES = (("A", 400, 1.0), ("B", 200, 1.55), ("C", 700, 0.55))         # the last number: how much of it is there


@figure("p5-07-check-which-is-warmer", size=(5.3, 3.1), kind="spectrum",
        alt="Three spectra A, B and C, one above the other, with a grey bar for the lamp in the middle. In A the lines on the left are about half as high as their partners on the right. In B the right side is high and the left side is low, less than a quarter. In C all lines are low, and the left ones are nearly as high as the right ones.")
def warmer(c):
    page(c, 5.3, 3.1)
    a = Axis(c, 1.4, 12.9, -550, 550, 1.2)
    for k, (name, T, much) in enumerate(SAMPLES):
        y = 5.5 - 2.15 * k
        c.segment((1.4, y), (12.9, y), color="light", width=0.7)
        c.polygon([(a(-9), y), (a(9), y), (a(9), y + 1.9), (a(-9), y + 1.9)], fill=GREY, color=None)
        for left, right in ((-550, -60), (60, 550)):
            c.path([(a(x), y + 0.9 * much * curve(x, T, GREEN)) for x in range(left, right + 1, 2)], width=1.2)
        c.text((1.0, y + 0.8), STRUT + r"\textbf{" + name + "}")
    a.draw((-400, -200, 0, 200, 400), "Raman shift in cm$^{-1}$", names=(f"{MINUS}400", f"{MINUS}200", "0", "200", "400"))
    says(c, 13.2, 0.3, "computed")
