"""P7, Chapter 2, fig:sit-summary-map. The places where volts sit, and what one can learn about each."""

from _p7 import STRUT, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-02-summary-map", size=(FULL, 3.3), kind="map",
        alt="Three boxes in a row: metal on metal, metal on liquid, liquid on liquid. Under them what each needs: electrons cross, one ion "
            "or the electron crosses, the quick ion runs ahead. All three lead to a box with a thick frame, the voltage of a cell. "
            "Beside it two more boxes with thick frames: the change of one step, and the distance from an agreed zero.")
def summary(c):
    page(c, FULL, 3.3)
    c.text((6.73, 8.08), STRUT + "Three borders. The height of one step stays unknown.")
    xs = (2.35, 6.73, 11.1)
    top = [box(c, x, 7.2, 3.9, 1.0, lines) for x, lines in zip(xs, (["metal on metal", "electrons cross"],
           ["metal on liquid", "one ion or electrons cross"], ["liquid on liquid", "the quick ion runs ahead"]), strict=True)]
    cell = box(c, 6.73, 4.45, 4.6, 1.0, ["the voltage of a cell", "electrons of two wires"], strong=True)
    for b in top:
        link(c, b, cell)
    c.text((6.85, 5.85), STRUT + "all steps add", pos="right", gap=0)
    change = box(c, 3.0, 1.6, 4.9, 1.0, ["change one liquid:", "how much one step moves"], strong=True)
    zero = box(c, 10.45, 1.6, 4.9, 1.0, ["keep one electrode:", "distance from an agreed zero"], strong=True)
    link(c, cell, change)
    link(c, cell, zero)
