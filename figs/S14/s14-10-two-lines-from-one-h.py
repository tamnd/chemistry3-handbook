"""S14, Chapter 10, fig:ice-two-lines-from-one-h. O, H and O in ice, with their distances to scale."""

from _s14 import MARK, page
from _s14_10 import dots, step, water

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

OO, OH = 276, 96
assert OO - OH == 180


@figure("s14-10-two-lines-from-one-h", size=(FULL, 2.35), kind="drawing",
        alt="Two oxygen atoms with a hydrogen atom on the line between them. A thick line of 96 pm joins the left oxygen and the hydrogen. A dotted line of 180 pm goes on from "
            "the hydrogen to the right oxygen. The whole distance is 276 pm.")
def lines(c):
    page(c, FULL, 2.35)
    k, x0, y = 8.6 / OO, 2.45, 3.35
    o1, h, o2 = (x0, y), (x0 + k * OH, y), (x0 + k * OO, y)
    q = step(o1, 104.5, k * OH * 0.62)
    c.segment(o1, step(o1, 104.5, k * OH * 0.5), width=4.0, color="muted")
    ch.atom(c, q, "H", r=0.3)
    water(c, o2, 0, r=0.52, long=k * OH * 0.62, width=4.0, h=0.58)
    c.segment(o1, h, width=6.0)
    dots(c, h, o2, 0.36, 0.52, r=0.075, gap=0.27)
    ch.atom(c, o1, "O", r=0.52, size="")
    ch.atom(c, h, "H", r=0.36, size="")
    ch.atom(c, o2, "O", r=0.52, size="")
    for a, b, h_, words in ((o1, h, 1.75, "96 pm"), (h, o2, 1.75, "180 pm"), (o1, o2, 0.85, "276 pm")):
        c.arrow(((a[0] + b[0]) / 2 - 0.65, h_), (a[0] + 0.03, h_), width=0.8)
        c.arrow(((a[0] + b[0]) / 2 + 0.65, h_), (b[0] - 0.03, h_), width=0.8)
        c.text(((a[0] + b[0]) / 2, h_), words, size="small")
    for p, low in ((o1, 0.65), (h, 1.55), (o2, 0.65)):
        c.segment((p[0], low), (p[0], y - 0.58), color="muted", width=0.6)
    c.text((h[0] - 0.55, 5.3), "covalent bond, inside", size="small")
    c.segment((o1[0] + 1.35, 5.05), (o1[0] + 1.35, y + 0.18), color="muted", width=0.7)
    c.text((8.6, 4.65), "hydrogen bond, to the next molecule", size="small", color=MARK)
    c.segment((8.1, 4.4), (8.1, y + 0.18), color=MARK, width=0.7)
