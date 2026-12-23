"""S2, Chapter 5, fig:stm-kitchen-far-away. The kettle stands at the back of the worktop, and the children sit across the room."""

from _s2 import _s1, INK, Art, box, ground, page, person, table
from _s2_steam import DRIFT, SPOUT, kettle, whitecloud

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-kitchen-far-away", size=(FULL, 3.3), kind="story",
        alt="A kitchen. On the left a kettle stands on a hot plate at the back of a worktop, and a white cloud is in the air near its spout. Grandfather stands beside it. "
            "Far away on the right, on the other side of the room, Mai and Sam sit at a table and look.")
def kitchen_far_away(c):
    page(c, FULL, 3.3)
    ground(c, 0.05, 0.05, 13.41, 8.33, floor=2.3)
    a = Art(c)
    a.shape(box(0.35, 1.5, 4.0, 3.85, 0.05), "#A9C6B4", "#3E6B53", 1.3)
    for x in (0.55, 2.3):
        a.shape(box(x, 1.75, x + 1.55, 3.45, 0.05), "#C3DACB", "#3E6B53", 1.1)
        a.dot((x + (1.3 if x < 1 else 0.25), 2.75), 0.09, "#F6C34C", INK, 0.9)
    a.shape(box(0.2, 3.85, 4.15, 4.15, 0.06), "#E9BE8A", "#9A6A3A", 1.3)
    a.shape(box(0.35, 4.13, 2.1, 4.28, 0.05), "#3B4049", INK, 1.1)
    k = Art(c, (1.2, 4.27), 0.62)
    kettle(k)
    whitecloud(k.sub((SPOUT[0] + 0.95, SPOUT[1] + 0.75), 0.95), DRIFT[:6])
    person(c, "grandfather", (6.45, 1.0), 0.6, left=(-1.2, 2.1), right=(1.15, 2.2), look=(-1.0, -0.2))
    for x, who in ((9.3, "mai"), (11.7, "sam")):
        person(c, who, (x, 1.05), 0.6, left=None, right=None, look=(-1.0, 0.2), legs=False)
    table(c, 7.9, 13.1, 2.65, 0.75, leg=0.45)
    for x, who in ((9.3, "mai"), (11.7, "sam")):
        for d in (-0.55, 0.55):
            Art(c).dot((x + d, 2.4), 0.17, _s1.PEOPLE[who]["skin"], INK, 1.1)
