"""P5, Chapter 1, fig:wlt-from-tube-to-levels. From a gap in the light to a ladder, and back."""

from _p5_01 import FULL, GREY, SHAKE, TURN, box, figure, link, page

H = 2.6


@figure("p5-01-from-tube-to-levels", size=(FULL, H), kind="map",
        alt="Five boxes in a chain. A gap in the light, its place on the axis, the energy of one packet, the distance of two levels, the ladder of the molecule. A last arrow goes from the ladder back to the gap: it tells where the next gap must be.")
def draw(c):
    c.view(0, 2.54 * FULL, 0, 2.54 * H)
    boxes = [box(c, 1.95, 5.1, 3.3, 1.2, ["a gap", "in the light"], colour=GREY), box(c, 6.8, 5.1, 3.3, 1.2, ["its place", "on the axis"], colour=GREY),
             box(c, 11.65, 5.1, 3.3, 1.2, ["energy of", "one packet"], colour=SHAKE), box(c, 11.65, 1.5, 3.3, 1.2, ["distance of", "two levels"], colour=SHAKE),
             box(c, 5.0, 1.5, 3.9, 1.2, ["the ladder", "of the molecule"], colour=TURN, strong=True)]
    for k, (words, side) in enumerate((("read", 1), ("times $hc$", 1), ("it fits", 1), ("many lines", 1))):
        link(c, boxes[k], boxes[k + 1], words, side=side)
    link(c, boxes[4], boxes[0], "the next gap", side=1, dash="dashed", colour=TURN)
