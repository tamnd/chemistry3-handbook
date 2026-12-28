"""Two people argue about a crystal: can patience grow one without a fault?"""

from _m2_vac import *
from chb.figlib.physics import person


@figure("m2-09-opening-two-people-argue", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two people stand on both sides of a clear cube of salt. The one on the left says: with enough patience I can grow a crystal without one fault. The one on the right says: the second law forbids it.")
def argue(c):
    page(c, FULL, 2.3)
    c.segment((0.5, 0.45), (13.1, 0.45), color="#D5D9DE", width=1.2)
    person(c, (1.2, 0.45), 3.0, arm=20)
    person(c, (12.3, 0.45), 3.0, arm=160)
    salt_cube(c, 5.7, 0.45, 1.7, BLUE, 0.86)
    for x0, x1, tip, rows, ink in ((2.0, 6.5, 1.75, ("With enough patience", "I can grow a crystal", "without one fault."), TEAL),
                                   (7.2, 11.6, 11.9, ("No. The second law", "forbids it."), AMBER)):
        y0, y1 = 3.55, 5.45
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(ink, 0.9), color=ink, width=1.2)
        side = x0 if tip < x0 else x1
        c.polygon([(side, 4.3), (tip, 3.55), (side, 3.9)], fill=tint(ink, 0.9), color=ink, width=1.2)
        c.segment((side, 4.27), (side, 3.93), color=tint(ink, 0.9), width=2.6)
        mid = (y0 + y1) / 2 + 0.24 * (len(rows) - 1) * 1.0
        lines(c, (x0 + x1) / 2, mid, rows, line=0.48)
