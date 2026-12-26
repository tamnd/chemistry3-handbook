"""P7, Chapter 4, fig:lay-wrong-every-current-reacts. The wrong picture, the right one, and a test."""

from _p7 import STRUT, electron, page
from _p7_04 import metal, wet_ion

from chb.figlib import FULL, figure


@figure("p7-04-wrong-every-current-reacts", size=(FULL, 2.7), kind="particles",
        alt="Left, with a cross: electrons go from the metal to four plus ions. Right, with a tick: four minus signs of electrons stand at the skin of the metal, and four plus "
            "ions stand in front of them. Below stands a test: hold the voltage; if the current ends, it filled a layer.")
def wrong(c):
    page(c, FULL, 2.7)
    for x0, words in ((0.6, "wrong: each electron goes over"), (7.3, "right: they stop at the skin")):
        c.path([(x0 + 1.5, 1.75), (x0 + 5.3, 1.75), (x0 + 5.3, 5.8), (x0 + 1.5, 5.8)], closed=True, color=None, fill="#E4EDF6")
        metal(c, x0, 1.75, x0 + 1.5, 5.8)
        c.text((x0 + 2.65, 6.35), STRUT + words)
    for k in range(4):
        y = 2.25 + 1.0 * k
        electron(c, 1.75, y)
        wet_ion(c, 3.9, y, 1)
        c.arrow((1.95, y), (3.5, y), width=1.0)
        electron(c, 8.6, y)
        wet_ion(c, 9.15, y, 1)
    for x, y, s in ((11.0, 2.6, 1), (11.6, 3.7, -1), (10.9, 4.9, -1), (12.0, 5.2, 1)):
        wet_ion(c, x, y, s)
    c.segment((3.6 - 0.9, 2.0), (3.6 + 0.9, 5.55), width=2.2, color="#B3261E")
    c.segment((3.6 - 0.9, 5.55), (3.6 + 0.9, 2.0), width=2.2, color="#B3261E")
    c.text((6.73, 1.15), STRUT + r"\textbf{Test:} hold the voltage still and wait.")
    c.text((6.73, 0.65), STRUT + "The current ends: it filled the layer. It goes on: electrons cross.")
