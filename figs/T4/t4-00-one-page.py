"""T4, One page of T1, I1 and O2, fig:t4-one-page. Three ideas and six groups of atoms that every chapter uses."""

import math

from _t4_00 import FULL, GONE, GREY, LINE, MASS, RIGHT, dotted_box, figure, page, stream, unit, words

H = 3.3
W = 6.5


def frame(c, x, y, n, head):
    c.rounded_rect(x, y, x + W, y + 3.95, 0.12, color="light", width=0.9, fill="#ffffff")
    words(c, x + 0.2, y + 3.67, f"{n}  {head}", pos="right", colour=MASS)


@figure("t4-00-one-page", size=(FULL, H), kind="drawing",
        alt="Four panels. 1, the balance: 100 tonnes go into a dotted line, 70 and 30 tonnes come out. 2, going round: of 100 parts only 25 react in one pass, 75 go back to the start, and in the end all have reacted. "
            "3, how far: two curves of the share at equilibrium against temperature; the one for a reaction that gives heat falls, the one for a reaction that takes heat rises, and each passes one half near its turning temperature. "
            "4, names: C=C alkene, O-H alcohol, C-H=O aldehyde, COOH acid, C-O-C in a ring of three: an oxide, six carbon atoms in a ring benzene.")
def way(c):
    page(c, FULL, H)
    a, b = (0.1, 4.3), (6.85, 4.3)
    p, q = (0.1, 0.15), (6.85, 0.15)
    frame(c, *a, 1, "What goes in comes out")
    box = unit(c, a[0] + 3.2, a[1] + 1.75, "plant", w=1.7)
    dotted_box(c, a[0] + 2.05, a[1] + 0.85, a[0] + 4.35, a[1] + 2.65)
    stream(c, (a[0] + 0.2, a[1] + 1.75), box)
    words(c, a[0] + 0.95, a[1] + 2.15, "100 t", colour=MASS)
    stream(c, (a[0] + 4.05, a[1] + 2.05), (a[0] + 5.3, a[1] + 2.05))
    words(c, a[0] + 5.4, a[1] + 2.05, "70 t", pos="right", colour=MASS)
    stream(c, (a[0] + 4.05, a[1] + 1.4), (a[0] + 5.3, a[1] + 1.4), kind="gone")
    words(c, a[0] + 5.5, a[1] + 1.4, "30 t", pos="right", colour=GONE)
    words(c, a[0] + W / 2, a[1] + 0.4, "Draw the line first, then count.", colour=LINE)

    frame(c, *b, 2, "A poor pass, a good plant")
    r, s = unit(c, b[0] + 2.15, b[1] + 1.65, "react", w=1.3), unit(c, b[0] + 4.5, b[1] + 1.65, "part", w=1.3)
    stream(c, (b[0] + 0.15, b[1] + 1.65), r)
    stream(c, r, s)
    stream(c, s, (b[0] + 6.3, b[1] + 1.65))
    stream(c, s, (b[0] + 0.95, b[1] + 1.65), kind="round", by=((b[0] + 4.5, b[1] + 2.85), (b[0] + 0.95, b[1] + 2.85)))
    words(c, b[0] + 2.7, b[1] + 3.1, "75 of 100 go back", colour="#6D28D9")
    words(c, b[0] + 5.75, b[1] + 2.1, "25", colour=MASS)
    words(c, b[0] + W / 2, b[1] + 0.4, "In the end nearly all of it has reacted.")

    frame(c, *p, 3, "How far, and at which temperature")
    x0, y0, w, h = p[0] + 0.75, p[1] + 0.75, 5.0, 2.35
    c.segment((x0, y0), (x0 + w, y0), color="ink", width=0.9)
    c.segment((x0, y0), (x0, y0 + h), color="ink", width=0.9)
    for sign, mid, ink, say, at in ((-1, 0.33, RIGHT, "gives heat", (1.05, 1.95)), (1, 0.7, "#B91C1C", "takes heat", (2.55, 1.75))):
        c.path([(x0 + w * k / 60, y0 + h * 0.9 / (1 + math.exp(-sign * 13 * (k / 60 - mid)))) for k in range(61)], color=ink, width=1.6)
        c.segment((x0 + w * mid, y0), (x0 + w * mid, y0 + h * 0.45), color=ink, width=0.8, dash="dashed")
        c.text((x0 + w * mid, y0 - 0.22), "$T_1$", color=ink, gap=0)
        words(c, x0 + at[0] + 0.05, y0 + at[1] + 0.2, say, pos="right", colour=ink)
    words(c, x0 + w + 0.1, y0 - 0.25, "hot", pos="left", colour=GREY)
    words(c, x0, y0 - 0.25, "cold", pos="right", colour=GREY)
    words(c, x0 - 0.45, y0 + h + 0.2, "share", pos="right", colour=GREY)

    frame(c, *q, 4, "Six names from Volume O2")
    names = ((r"$\mathrm{C{=}C}$", "alkene"), (r"$\mathrm{C{-}OH}$", "alcohol"), (r"$\mathrm{{-}CHO}$", "aldehyde"), (r"$\mathrm{{-}COOH}$", "acid"))
    for k, (f, say) in enumerate(names):
        yy = q[1] + 3.0 - 0.72 * k
        c.text((q[0] + 0.95, yy), f, gap=0)
        words(c, q[0] + 1.75, yy, say, pos="right")
    m = (q[0] + 4.15, q[1] + 2.55)
    ring = [(m[0] + 0.45 * math.cos(math.radians(90 + 60 * k)), m[1] + 0.45 * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    c.polygon(ring, color="ink", width=1.2, fill=None)
    c.circle(m, 0.26, color="ink", width=0.9, fill=None)
    words(c, m[0] + 0.7, m[1], "benzene", pos="right")
    t = (m[0], q[1] + 1.15)
    corners = [(t[0] - 0.48, t[1] - 0.3), (t[0] + 0.48, t[1] - 0.3), (t[0], t[1] + 0.45)]
    c.segment(corners[0], corners[1], color="ink", width=1.2)
    for e in corners[:2]:
        c.segment(e, (e[0] + 0.72 * (corners[2][0] - e[0]), e[1] + 0.72 * (corners[2][1] - e[1])), color="ink", width=1.2)
    c.text(corners[2], "O", color="#B91C1C", gap=0)
    words(c, t[0] + 0.7, t[1], ["oxide,", "a ring"], pos="right")
