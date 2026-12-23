"""E1, Chapter 6, fig:pan-angle. The contact angle of three drops with the same volume, read through the water."""

from _e1 import page
from _e1_06 import CHROME, FILL, MARK, STEEL, drop, polar, quad, tint

from chb.figlib import FULL, figure

DROPS = ((30, "holds water well"), (90, "in between"), (125, "holds water badly"))


@figure("e1-06-angle-read-three-times", size=(FULL, 1.75), kind="drawing",
        alt="Three drops of the same amount of water from the side. At the right edge of each a line touches the drop, and an arc through the water "
            "marks the angle with the floor. The first drop is flat with 30 degrees, the second is half a ball with 90 degrees, the third leans "
            "over its edge with 125 degrees.")
def angles(c):
    page(c, FULL, 1.75)
    y = 1.35
    for (theta, words), x in zip(DROPS, (2.2, 6.7, 11.2), strict=True):
        quad(c, x - 2.0, y - 0.28, x + 2.0, y, color=None, fill=tint(STEEL, 0.6), layer=FILL)
        c.segment((x - 2.0, y), (x + 2.0, y), color=STEEL, width=0.9)
        w, _, _ = drop(c, x, y, theta, 2.0)
        e = (x + w / 2, y)
        c.segment(e, polar(e, 180 - theta, 1.75), color=CHROME, width=1.1, layer=MARK)
        c.path([polar(e, 180 - theta + theta * k / 40, 0.5) for k in range(41)], color=CHROME, width=1.3, layer=MARK)
        c.text((x, y - 0.65), f"{theta}°", pos="center")
        c.text((x, y - 1.1), words, pos="center")
