"""S1, Chapter 7, fig:stk-magnet-crane. The crane with its magnet over the heap, and the children far away with the grandfather."""

from _s1 import Art, box, ground, page, person
from _s1_07 import big_magnet, crane, piece

from chb.figlib import FULL, figure

COLOURS = "real"
HEAP = (("chair", (2.35, 1.75), 0.72, 8), ("bucket", (4.2, 1.9), 0.68, -12), ("tyre", (1.55, 0.75), 0.75, 0), ("pan", (5.3, 0.95), 0.72, 12), ("aluminium", (2.95, 0.65), 0.72, 0),
        ("steel", (4.05, 0.65), 0.72, 6), ("ball", (6.45, 0.6), 0.5, 0))


@figure("s1-07-magnet-crane", size=(FULL, 3.6), kind="story",
        alt="A yellow crane stands beside a heap of old things. A large round magnet hangs on its rope over the heap. In the heap lie a tyre, a wooden chair, a pan, a "
            "metal bucket, a plastic ball, a can with a square sign and a can with a round sign. The grandfather and Sam stand far behind a fence and look on.")
def magnet_crane(c):
    page(c, FULL, 3.6)
    ground(c, 0, 0, 13.46, 9.14, floor=1.6, wall="#E4F2FA", under="#D9CDB8")
    person(c, "sam", (10.9, 1.75), 0.24, left=(-0.9, 2.2), right=(1.0, 4.4), look=(-1, 0))
    person(c, "grandfather", (11.9, 1.75), 0.24, left=(-1.5, 2.6), right=(1.0, 2.0), look=(-1, 0))
    a = Art(c)
    for x in (10.25, 11.05, 11.85, 12.65):                   # the fence
        a.made(box(x, 1.5, x + 0.18, 2.75, 0.03), "wood", 90)
    for y in (1.85, 2.35):
        a.made(box(10.1, y, 13.0, y + 0.16, 0.03), "wood")
    top = crane(c, (8.35, 0.65), 1.0)
    big_magnet(c, top, 4.3, 1.45)
    for name, p, s, turn in HEAP:
        piece(c, name, p, s, turn)
