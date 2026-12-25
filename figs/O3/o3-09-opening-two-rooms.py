"""O3, Chapter 9, fig:cuh-opening-two-rooms. A full room with a slow gate and a nearly empty room with a slide; the door between them is open."""

from _o3_09 import A_INK, B_INK, C_INK, GREY, both, math, np, page, person, say, tint

from chb.figlib import FULL, figure


@figure("o3-09-opening-two-rooms", size=(FULL, 2.35), kind="story",
        alt="A hall with two rooms and an open door between them. Eighteen people stand in the left room, whose exit is a narrow gate with "
            "a guard. Two people stand in the right room, whose exit is a wide slide. A question mark stands outside each exit.")
def views(c):
    page(c, FULL, 2.35)
    x0, m, x1, y0, y1 = 2.6, 7.0, 11.0, 1.15, 4.75
    for a, b, ink in ((x0, m, A_INK), (m, x1, B_INK)):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], closed=True, color=None, fill=tint(ink, 0.92))
    c.segment((x0, y0), (x1, y0), color="ink", width=1.6)
    c.segment((x0, y1), (x1, y1), color="ink", width=1.6)
    for x, high in ((x0, 1.15), (m, 1.9), (x1, 1.5)):
        c.segment((x, y0 + high), (x, y1), color="ink", width=1.6)
    for row, n in ((2.95, 5), (2.05, 6), (1.2, 7)):
        for k in range(n):
            person(c, x0 + 0.4 + 0.26 * (7 - n) + 0.52 * k, row, 0.95, A_INK)
    person(c, 8.3, 1.2, 0.95, B_INK)
    c.path([(9.35, y0), (9.35, 1.6), (x1, 1.6)], color="ink", width=1.2)
    person(c, 10.0, 1.6, 0.95, B_INK)
    c.arrow((6.5, 1.95), (7.6, 1.95), color=GREY, width=1.0, both=True)
    say(c, 7.0, 5.1, "wide open door", color="mutedtext")
    c.segment((x0 - 0.3, y0), (x0 - 0.3, y0 + 0.75), color="ink", width=1.2)
    c.segment((x0 - 0.7, y0), (x0 - 0.7, y0 + 0.75), color="ink", width=1.2)
    for k in (0.25, 0.5, 0.75):
        c.segment((x0 - 0.7, y0 + k), (x0 - 0.3, y0 + k), color="ink", width=0.8)
    person(c, x0 - 1.15, y0, 1.05, C_INK)
    c.segment((0.15, y0), (x0, y0), color="ink", width=0.8)
    say(c, 1.75, 0.6, "gate, slow guard")
    slide = [(x1 + 2.0 * s, y0 - 0.55 * (1 - math.cos(math.pi * s)) / 2) for s in np.linspace(0, 1, 30)]
    c.path(slide, color="ink", width=1.6)
    c.path([(x, y + 0.45) for x, y in slide], color="ink", width=0.9)
    c.path([(11.4, 2.1), (12.2, 1.95), (12.9, 1.45)], color=B_INK, width=1.1, arrow="->")
    say(c, 12.3, 0.25, "slide")
    say(c, 1.2, 3.3, "?", size="Large")
    say(c, 12.3, 3.3, "?", size="Large")
