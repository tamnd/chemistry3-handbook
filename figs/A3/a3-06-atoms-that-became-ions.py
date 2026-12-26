"""A3, Chapter 6, fig:flm-became-ions. The same sodium in two flames, once with much potassium.

In both flames ions of sodium times electrons over atoms of sodium is 3, so the sketch keeps the balance of the text.
"""

from _a3 import DISTURB, page
from _a3_06 import atom, burner, electron, flame, ion, words

from chb.figlib import FULL, figure

H = 3.2
ROWS = ((0.07, 5), (0.17, 6), (0.27, 6), (0.37, 6), (0.47, 5), (0.58, 4), (0.69, 3))      # height as a part of the flame, places in the row
LEFT = "...a. .e..i. a...e. ..i... e...a .i.. ...".replace(" ", "")
RIGHT = "eeake ekekek kaekia ekekek akeke kaek eke".replace(" ", "")


def count(s):
    """Atoms and ions of sodium, ions of potassium, electrons."""
    return tuple(s.count(k) for k in "aike")


assert len(LEFT) == len(RIGHT) == 35 and count(LEFT) == (3, 3, 0, 3) and count(RIGHT) == (5, 1, 14, 15), (count(LEFT), count(RIGHT))
assert 3 * 3 / 3 == 1 * 15 / 5 == 3


@figure("a3-06-atoms-that-became-ions", size=(FULL, H), kind="particles",
        alt="Two flames. In the left one, with sodium only, there are three sodium atoms, three sodium ions and three electrons. "
            "In the right one, with much potassium, there are five sodium atoms, one sodium ion, 14 potassium ions and 15 electrons.")
def balance(c):
    page(c, FULL, H)
    for x, name, places in ((3.4, "sodium alone", LEFT), (8.6, "sodium and much potassium", RIGHT)):
        burner(c, x, 1.55, 0.5, 0.7)
        flame(c, x, 1.55, 3.5, 6.2, core=False)
        words(c, x, 0.4, name)
        k = 0
        for part, n in ROWS:
            for j in range(n):
                what, px, py = places[k], x + 0.56 * (j - (n - 1) / 2), 1.55 + 6.2 * part + 0.07 * (-1) ** j
                k += 1
                if what == "a":
                    atom(c, px, py, 0.16)
                elif what in "ik":
                    ion(c, px, py, 0.18, "#1D4ED8" if what == "i" else DISTURB)
                elif what == "e":
                    electron(c, px - 0.06, py)
    for y, draw, t in ((6.3, lambda y: atom(c, 11.2, y, 0.16), "sodium atom"), (5.6, lambda y: ion(c, 11.2, y, 0.18), "sodium ion"),
                       (4.9, lambda y: ion(c, 11.2, y, 0.18, DISTURB), "potassium ion"), (4.2, lambda y: electron(c, 11.14, y), "electron")):
        draw(y)
        words(c, 11.5, y, t, pos="right")
