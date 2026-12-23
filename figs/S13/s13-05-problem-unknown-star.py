"""S13, Chapter 5, fig:fla-problem-unknown-star. The dark lines of a star that the book made up, over the lines of four elements.
The star has hydrogen, sodium and calcium; the calcium line at 422.67 nm is left without an owner. Lines of sansonetti2005."""

from _s13 import page
from _s13_05 import LINES, NAMES, strip
from _s13_lines import DARK, Scale

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-problem-unknown-star", size=(FULL, 2.6), kind="spectrum",
        alt="A band of all colours with six dark lines at 410, 423, 434, 486, 589 and 656 nanometres. Below it the bright lines of hydrogen, helium, sodium and mercury on the same axis.")
def star(c):
    page(c, FULL, 2.6)
    x0, x1 = 2.6, 12.8
    band = Scale(c, (x0, 4.75, x1, 5.85), 390, 720)
    band.band(390, 720)
    for nm in (*LINES["H"], 589.3, 422.67):
        c.segment((band(nm), 4.75), (band(nm), 5.85), color=DARK, width=1.8)
    c.text((x0 - 0.2, 5.3), "the star", pos="left", gap=0)
    for k, el in enumerate(("H", "He", "Na", "Hg")):
        y = 3.75 - 0.75 * k
        s = strip(c, x0, x1, y, 0.58, el, 390, 720, 1.6)
        c.text((x0 - 0.2, y + 0.29), NAMES[el], pos="left", gap=0)
    s.axis(range(400, 701, 50), "wavelength", "nm")
