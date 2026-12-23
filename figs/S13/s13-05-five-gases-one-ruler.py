"""S13, Chapter 5, fig:fla-five-gases-one-ruler. The strong visible lines of five elements, one above the other, from the list of NIST."""

from _s13 import page
from _s13_05 import NAMES, strip

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-five-gases-one-ruler", size=(FULL, 2.85), kind="spectrum", aspect="auto",
        alt="Five dark strips over one axis from 390 to 720 nanometres. Hydrogen has four lines: red, blue green, blue and violet. Helium has eight lines from violet to red. "
            "Neon has sixteen, and fifteen of them are yellow, orange or red. Sodium has two yellow lines that almost touch. Mercury has two yellow lines, a green, a blue and a violet one.")
def five(c):
    page(c, FULL, 2.85)
    x0, x1 = 2.2, 13.1
    for i, el in enumerate(("H", "He", "Ne", "Na", "Hg")):
        y = 1.2 + 1.18 * (4 - i)
        s = strip(c, x0, x1, y, 0.95, el, width=1.4)
        c.text((x0 - 0.2, y + 0.47), NAMES[el], pos="left", gap=0)
    s.axis(range(400, 701, 50), "wavelength", "nm")
