"""P4, Chapter 13, fig:jum-norrish-and-porter. A wheel closes two contacts, and the angle between them is the delay."""

from _p4_13 import FULL, HIDDEN, LIGHT, PUSH, UNDER, bulb, lines, math, page, ring, tint

from chb.figlib import figure


@figure("p4-13-norrish-and-porter", size=(FULL, 2.6), kind="apparatus",
        alt="A turning wheel with one pin and two contacts at its rim. The first contact is joined by a wire to a long lamp over a cell, the second to a small lamp beside it. A photographic plate "
            "stands behind the cell.")
def wheel(c):
    page(c, FULL, 2.6)
    p, r = (2.6, 3.1), 1.55
    c.circle(p, r, n=100, width=1.3, fill=tint("ink", 0.92))
    c.circle(p, 0.12, n=20, fill="ink")
    ring(c, p, 0.95, 200, 90, color="ink", width=1.4)
    at = lambda a, q: (p[0] + q * math.cos(math.radians(a)), p[1] + q * math.sin(math.radians(a)))
    c.segment(p, at(75, r), width=1.4)
    c.circle(at(75, r), 0.13, n=20, fill="ink")
    for a, colour, end in ((50, PUSH, (6.7, 5.05)), (5, LIGHT, (5.4, 1.85))):
        q = at(a, r + 0.22)
        c.circle(q, 0.14, n=20, color=colour, fill=colour)
        c.path([q, (end[0] - 1.0 if a == 50 else 4.9, q[1]), (end[0] - 1.0 if a == 50 else 4.9, end[1]), end] if a == 5 else [q, (4.4, end[1]), end], color=colour, width=1.3)
    c.text(at(28, r + 0.55), "delay", pos="right", gap=0)
    c.text((2.6, 0.9), "a wheel that turns", pos="center")
    c.rounded_rect(6.7, 4.8, 10.7, 5.3, 0.2, color=PUSH, fill=tint(PUSH, 0.75), width=1.2)
    c.text((8.7, 5.75), "first flash", pos="center", color=PUSH)
    c.polygon([(6.9, 1.4), (10.5, 1.4), (10.5, 2.3), (6.9, 2.3)], fill=tint(HIDDEN, 0.75), width=1.2)
    c.text((8.7, 1.85), "cell", pos="center")
    for x in (7.3, 8.7, 10.1):
        c.path([(x, 4.65), (x, 2.45)], color=PUSH, width=1.6, arrow="->")
    bulb(c, 5.75, 1.85, 0.27)
    c.text((5.75, 0.95), "second flash", pos="center", color=LIGHT)
    c.path([(6.3, 1.85), (6.85, 1.85)], color=LIGHT, width=1.8, arrow="->")
    c.path([(10.6, 1.85), (11.9, 1.85)], color=LIGHT, width=1.8, arrow="->")
    c.polygon([(12.0, 0.9), (12.3, 0.9), (12.3, 2.8), (12.0, 2.8)], fill=tint("ink", 0.7), width=1.1)
    lines(c, 12.15, 3.6, "photographic", "plate")
