"""P4, Chapter 13, fig:jum-check-mirror. How far must the mirror move for 2.0 ps?"""

from _p4_13 import HIDDEN, LIGHT, WIDE, page

from chb.figlib import figure

assert round(2.0e-12 * 3.0e8 / 2 * 1000, 6) == 0.30


@figure("p4-13-check-mirror", size=(WIDE, 1.55), kind="apparatus",
        alt="A ray of light goes to a pair of mirrors on a rail and comes back beside itself. The mirrors stand at the mark zero, and dashed mirrors stand further away. The distance between them has a question mark.")
def check(c):
    page(c, WIDE, 1.55)
    a, b, x0, x1 = 3.2, 2.2, 5.0, 8.2
    c.path([(0.4, a), (x0, a), (x0, b), (0.4, b)], color=LIGHT, width=2.0, arrow="->")
    for x, dash in ((x0, "solid"), (x1, "dashed")):
        c.segment((x - 0.35, a + 0.35), (x + 0.35, a - 0.35), width=2.4, dash=dash)
        c.segment((x + 0.35, b + 0.35), (x - 0.35, b - 0.35), width=2.4, dash=dash)
    c.segment((3.9, 1.4), (10.2, 1.4), width=1.0)
    for i in range(13):
        c.segment((3.9 + 0.5 * i, 1.4), (3.9 + 0.5 * i, 1.25), width=0.8)
    c.text((x0, 0.85), "0", pos="center")
    c.path([(x0 + 0.5, 2.7), (x1 - 0.5, 2.7)], color=HIDDEN, width=1.8, arrow="<->")
    c.text(((x0 + x1) / 2, 3.1), "how far?", pos="center", color=HIDDEN)
    c.text((x1, 0.85), "2.0 ps later", pos="center")
