"""S2, Back matter, fig:s2-find-the-drop. One room and one yard, and the drop in eight places."""

from _s2 import _s1, box, cloud, page, pool, rim, table
from _s2_00 import CM, INK, SMALL, Art, dish, droplet
from _s2_can import can
from _s2_ice import block
from _s2_steam import kettle

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-99-find-the-drop", size=(FULL, 3.6), kind="drawing",
        alt="A kitchen with a large window. A drop with two eyes is in eight places: in a puddle on the floor, in a block of ice on a plate, at the "
            "spout of a kettle, on a cold can, in an apple, in a cloud outside, on a snowflake at the window, and in the air of the room, where it "
            "has only a dashed line.")
def find_the_drop(c):
    page(c, FULL, 3.6)
    a, h = Art(c), CM * 3.6
    _s1.ground(c, 0.05, 0.05, 13.4, h - 0.05, floor=2.1)
    a.shape(box(1.0, 5.0, 7.4, 8.7, 0.08), "#7FB4D8", "#7A4B22", 4.0)
    cloud(Art(c, (2.75, 6.5), 1.35), "#FFFFFF", "#7F8894")
    SMALL["snowflake"](Art(c, (6.05, 7.1), 0.95))
    a.stroke([(4.55, 5.0), (4.55, 8.7)], "#7A4B22", 4.0, soft=False)
    table(c, 1.2, 12.6, 4.5, 1.1, leg=0.9)
    pool(Art(c, (6.6, 1.15), 1.0), rim(1.5))
    dish(Art(c, (3.1, 3.95), 1.1), 1.0)
    block(Art(c, (3.1, 3.85), 0.85), 0.05, puddle=0)
    kettle(Art(c, (5.4, 3.75), 0.62))
    can(Art(c, (9.05, 3.75), 0.85), 1.0)
    _s1.apple(Art(c, (11.1, 3.8), 0.9))
    for x, y, r, seen in ((6.6, 1.2, 0.3, True), (3.0, 4.35, 0.28, True), (6.25, 4.55, 0.28, True), (9.05, 4.6, 0.26, True), (11.1, 4.4, 0.28, True),
                          (2.75, 7.0, 0.3, True), (6.05, 7.05, 0.26, True), (9.9, 7.2, 0.4, False)):
        droplet(Art(c, (x, y)), r, seen)
