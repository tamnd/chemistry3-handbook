"""P1, Chapter 5, fig:lin-opening. Light with every colour, and under it the four visible lines of hydrogen on the same
scale. The wavelengths of the lines are measured values in air (sansonetti2005)."""

from _p1_05 import CODES, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them


@figure("p1-05-opening", size=(FULL, 2.1), kind="spectrum", aspect="auto",
        alt="Two strips over one scale of wavelength from 380 to 750 nanometres. The upper strip runs without a gap from "
            "violet over blue, green, yellow and orange to red. The lower strip is dark and has four thin lines: violet at "
            "410.2, blue violet at 434.0, blue green at 486.1 and red at 656.3 nanometres.")
def opening(c):
    Strip(c, 0, 13.3, 2.7, 3.9).band(lambda w: 0.95)
    c.text((0, 3.9), "white light through a prism", pos="above right", gap=2)
    Strip(c, 0, 13.3, 0, 1.2).ground().lines(CODES["H"], width=2.0).scale()
    c.text((0, 1.2), "the light of a tube with hydrogen", pos="above right", gap=2)
