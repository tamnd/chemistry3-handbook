"""P7, Chapter 14, fig:abs-check-which-difference. Eight places, for a question."""

from _p7 import COPPER, STRUT, liquid, page, plate, vessel

from chb.figlib import FULL, MARK, figure

PLACES = {"A": (4.3, 2.0), "B": (9.1, 2.0), "W": (6.7, 1.6), "S": (6.7, 3.75), "P": (3.35, 4.3), "Q": (10.05, 4.3), "D": (2.0, 5.75), "E": (11.4, 5.75)}


@figure("p7-14-check-which-difference", size=(FULL, 2.6), kind="drawing",
        alt="A vessel with water. Two plates of different metals stand in it and rise above the water. A copper wire leaves each plate. Letters mark eight places: A and B inside the plates, W inside the "
            "water, P just outside the left plate, Q just outside the right plate, S just above the water, D and E in the two copper wires.")
def places(c):
    page(c, FULL, 2.6)
    liquid(c, 2.4, 0.4, 11.0, 3.2)
    vessel(c, 2.4, 0.4, 11.0, 3.9)
    plate(c, 3.95, 0.9, 4.65, 5.1)
    plate(c, 8.75, 0.9, 9.45, 5.1, "#8895A1")
    for x, e in ((4.3, 1.0), (9.1, 12.4)):
        c.polyline([(x, 5.1), (x, 5.75), (e, 5.75)], width=2.2, color=COPPER)
    for name, p in PLACES.items():
        c.circle(p, 0.27, color="accent", width=1.0, fill="white", layer=MARK)
        c.text(p, STRUT + name, color="accent")
