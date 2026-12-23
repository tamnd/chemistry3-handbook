"""S14, Chapter 11, fig:gia-one-layer. One layer of carbon atoms, seen at an angle."""

from _s14_11 import STRUT, View, page, paint, sheet

from chb.figlib import FULL, figure


@figure("s14-11-one-layer", size=(FULL, 1.95), kind="crystal",
        alt="One flat layer of balls and lines, seen at an angle. All lines form rings of six, and the rings share their sides. Nothing lies over it or under it.")
def one_layer(c):
    page(c, FULL, 1.95)
    pts, links = sheet(9, 6)
    paint(c, View(6.73, 2.8, 0.52, az=12, el=24), pts, links, r=0.12)
    c.text((6.73, 0.3), STRUT + "one atom high")
