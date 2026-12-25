"""P5, Chapter 9, fig:cfl-why-n-weak. The lone pair lies in the plane, the empty cloud above and below it."""

from _p5 import atom
from _p5_09 import FULL, GREY, SHAKE, W, figure, page, say, says, tint
from _rows_09 import lobe

H = 2.6


@figure("p5-09-why-n-is-weak", size=(FULL, H), kind="orbital",
        alt="Three drawings of a group C=O. Left, the lone pair lies flat in the plane of the molecule, with a plus half to the front and a minus half to the back of the oxygen; it is zero in the upright plane through the bond. Middle, the pi-star cloud stands above and below the plane and is zero in it. Right, the oxygen seen from its end: the product of the two clouds has four equal pieces, plus and minus by turns, and there is no side with more plus.")
def draw(c):
    page(c, FULL, H)
    for k, t in enumerate(("lone pair n: in the plane", "π* cloud: above and below", "both multiplied, seen from the O")):
        say(c, 2.25 + 4.45 * k, 6.15, t, pos="center", size="small")
    for k in range(2):
        x, y = 1.45 + 4.45 * k, 3.4
        plane = [(x - 1.1, y - 0.75), (x + 2.05, y - 0.75), (x + 2.75, y + 0.75), (x - 0.4, y + 0.75)]
        c.polygon(plane, color=GREY, width=0.6, fill=tint(GREY, 0.92), layer=0)
        a, b = (x + 0.05, y), (x + 1.45, y)
        if k == 0:
            lobe(c, *b, 65, 0.85, 0.3, plus=False)
            lobe(c, *b, 245, 0.85, 0.3)
        else:
            for p, d, s in ((a, 100, True), (a, 260, False), (b, 80, False), (b, 280, True)):
                lobe(c, *p, d, 1.45, 0.36, plus=s)
        c.segment(a, b, color=GREY, width=2.6)
        atom(c, *a, "C", 0.24)
        atom(c, *b, "O", 0.24)
    x, y = 11.15, 3.4
    c.segment((x - 1.75, y), (x + 2.15, y), color=GREY, width=1.0)
    say(c, x + 2.2, y - 0.28, "plane", pos="left", size="footnotesize", color="mutedtext")
    for d, s in ((45, True), (135, False), (225, True), (315, False)):
        lobe(c, x, y, d, 1.45, 0.42, plus=s)
    atom(c, x, y, "O", 0.24)
    say(c, 2.25, 1.35, "node: the upright plane", pos="center", color="mutedtext")
    say(c, 6.7, 1.35, "node: the grey plane", pos="center", color="mutedtext")
    say(c, 11.15, 1.35, "plus and minus balance", pos="center", color=SHAKE)
    says(c, W - 0.3, 0.4, "drawn, not computed")
