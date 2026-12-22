"""S13, Chapter 7, fig:roo-rings-count-cloud-shows. Lithium twice: the rings of Chapter 6, and a cloud from a rough model."""

from _s13 import page, shells
from _s13_07 import field, lithium, ruler, speckle, spot

from chb.figlib import FULL, figure

IN, OUT = lithium(3000)


@figure("s13-07-rings-count-cloud-shows", size=(FULL, 2.6), kind="drawing",
        alt="Lithium in two drawings. Left: a nucleus and two dashed rings, with two electrons on the inner ring and one on the outer. "
            "It is good for counting: 2, 1. Right: a small thick cloud in the middle of a wide thin one, with no gap between them. It is "
            "good for showing where the electrons are found.")
def both(c):
    page(c, FULL, 2.6)
    for x in (0.1, 6.95):
        field(c, x, 1.05, 6.4, 5.4)
    spot(c, 3.3, 3.75, 0.16)
    shells(c, 3.3, 3.75, (2, 1), first=0.85, step=1.0, r=0.17, start=60)
    c.label((5.75, 5.95), r"2,\,1", pos="center")
    s = 5.4
    speckle(c, ((10.15 + s * a, 3.75 + s * b) for a, b in OUT if max(abs(a), abs(b)) < 0.47), size=1.1, colour="#60A5FA")
    speckle(c, ((10.15 + s * a, 3.75 + s * b) for a, b in IN), size=0.9)
    spot(c, 10.15, 3.75, 0.06)
    ruler(c, 12.45, 1.75, s, 0.2)
    c.text((3.3, 0.7), "The rings count: 2 and 1.", pos="center", size="small")
    c.text((3.3, 0.25), "They do not show a place.", pos="center", size="small")
    c.text((10.15, 0.7), "The cloud shows where, and how often.", pos="center", size="small")
    c.text((10.15, 0.25), "You cannot count electrons in it.", pos="center", size="small")
