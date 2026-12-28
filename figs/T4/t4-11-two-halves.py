"""T4, Chapter 11, fig:btx-two-halves. A dye as two halves and the azo bridge. Only on paper: no groups, no route."""

from _t4_11 import FULL, NITRO, RING, ROUND, arrow, bond, f, figure, hexa, math, page, tint, words

H = 2.6


@figure("t4-11-two-halves", size=(FULL, H), kind="structure",
        alt="Left: a benzene ring on a green card with the words left half. Right: two joined rings on a blue card with the words right half. Between them on a violet card two nitrogen atoms with a double bond, the azo bridge. Below, an arrow for the row over the whole molecule.")
def draw(c):
    page(c, FULL, H)
    y = 4.2
    for x0, x1, ink in ((0.4, 4.6, RING), (4.85, 8.05, ROUND), (8.3, 13.2, NITRO)):
        c.rounded_rect(x0, 2.6, x1, 5.9, 0.14, color=ink, width=1.0, fill=tint(ink, 0.88))
    a = hexa(c, 2.7, y, 0.75, turn=0, colour=RING, width=1.8)
    b = hexa(c, 9.9, y, 0.75, turn=0, colour=NITRO, width=1.8)
    s = 0.75 * math.sqrt(3) / 2
    hexa(c, 9.9 + 1.5 * 0.75, y + s, 0.75, turn=0, colour=NITRO, width=1.8, inner=(1, 5))
    p, q = a(0), b(180)
    n1, n2 = (5.85, y + 0.25), (7.05, y - 0.25)
    c.segment(p, (n1[0] - 0.24, n1[1] - 0.05), width=1.4)
    c.segment((n2[0] + 0.24, n2[1] + 0.05), q, width=1.4)
    bond(c, (n1[0] + 0.24, n1[1] - 0.1), (n2[0] - 0.24, n2[1] + 0.1), 2, colour=ROUND)
    for n in (n1, n2):
        c.text(n, f("N"), pos="center", color=ROUND, gap=0)
    words(c, 2.5, 6.4, "left half", colour=RING)
    words(c, 6.45, 6.4, "azo bridge", colour=ROUND)
    words(c, 10.75, 6.4, "right half", colour=NITRO)
    c.path([(1.95, 1.7), (11.8, 1.7)], arrow="<->", width=1.1, color="ink")
    words(c, 6.87, 1.15, "one row of double and single bonds: this takes the light")
