"""S15, Chapter 4, fig:kar-hall-of-the-congress. An old print of the house of the parliament of Baden in Karlsruhe."""

from _s15 import page

from chb.figlib import FULL, figure, photo


@figure("s15-04-hall-of-the-congress", size=(FULL, 3.4), kind="photograph",
        alt="An old print of a large house of three floors at the corner of a street. The corner is round and has tall windows. Trees stand in front of it, and two people walk along a wall on the other side.")
def hall(c):
    page(c, FULL, 3.4)
    photo.show(c, photo.read("photos/karlsruhe-staendehaus"), width=10.9, at=(1.28, 8.55), credit=False)
    c.text((6.73, 0.35), "Unknown artist; printed in Edmund Sander, Karlsruhe, 1911; public domain")
