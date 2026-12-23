"""S14, Chapter 1, fig:tie-three-ways. Give, share, pool: where the outer electrons are before and after."""

import math

from _s14_01 import MARK, MINUS, cloud, molecule, page, panel, sign, tint

from chb.figlib import FULL, figure


@figure("s14-01-three-ways", size=(FULL, 2.75), kind="particles",
        alt="Three panels. Give: a sodium atom hands its outer electron to a chlorine atom, and a plus ion stands beside a minus ion. Share: two hydrogen "
            "atoms hold one pair of electrons between them. Pool: nine plus ions of copper stand in rows, and the electrons are everywhere between them.")
def ways(c):
    page(c, FULL, 2.75)
    w = 4.3
    for k, (head, words) in enumerate((("give", "an electron moves over"), ("share", "two atoms hold a pair"), ("pool", "all hold all"))):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.8, x + w, 6.3)
        c.text((x + w / 2, 6.65), rf"\textbf{{{head}}}", pos="center", color=MARK)
        c.text((x + w / 2, 0.35), words, pos="center")
    # give
    x = 0.1
    cloud(c, (x + 1.1, 5.0), 0.75)
    cloud(c, (x + 3.1, 5.0), 0.75)
    c.label((x + 1.0, 5.0), r"\mathrm{Na}", pos="center")
    c.label((x + 3.2, 5.0), r"\mathrm{Cl}", pos="center")
    sign(c, (x + 1.65, 5.25), False, 0.12)
    c.path([(x + 2.12 - 0.4 * math.cos(math.radians(a)), 5.42 + 0.4 * math.sin(math.radians(a))) for a in range(10, 151, 10)], color=MINUS, width=1.2, arrow="->")
    c.arrow((x + 2.15, 4.0), (x + 2.15, 3.3), color="muted", width=1.0)
    cloud(c, (x + 1.35, 2.1), 0.5)
    cloud(c, (x + 2.75, 2.1), 0.9)
    c.label((x + 1.35, 2.1), r"\mathrm{Na^+}", pos="center")
    c.label((x + 2.75, 2.1), r"\mathrm{Cl^-}", pos="center")
    # share
    x = 4.6
    for u in (1.1, 3.2):
        cloud(c, (x + u, 5.0), 0.7)
        sign(c, (x + u, 5.0), True, 0.15)
        sign(c, (x + u + (0.35 if u < 2 else -0.3), 5.0 + (0.3 if u < 2 else -0.35)), False, 0.12)
    c.arrow((x + 2.15, 4.0), (x + 2.15, 3.3), color="muted", width=1.0)
    molecule(c, (x + 2.15, 2.1), 0.8, 0.52, colour=MINUS, k=0.86)
    for s in (-1, 1):
        sign(c, (x + 2.15 + 0.52 * s, 2.1), True, 0.15)
        sign(c, (x + 2.15 + 0.05 * s, 2.1 + 0.2 * s), False, 0.12)
    # pool
    x = 9.1
    c.rounded_rect(x + 0.35, 1.15, x + 3.95, 5.95, 0.2, color=tint(MINUS, 0.5), width=0.8, fill=tint(MINUS, 0.88))
    spots = ((0.75, 2.6), (1.6, 1.45), (1.7, 3.25), (2.75, 2.9), (2.65, 1.4), (3.65, 2.5), (0.7, 4.3), (1.6, 4.7), (2.65, 4.4), (3.6, 4.0), (2.2, 5.75), (0.65, 5.65))
    for i in range(3):
        for j in range(3):
            q = (x + 1.15 + i * 1.0, 1.95 + j * 1.55)
            c.circle(q, 0.33, color="#B45309", width=0.8, fill="white")
            c.label(q, "+", pos="center")
    for p in spots:
        sign(c, (x + p[0], p[1]), False, 0.1)
    c.text((x + 2.15, 3.02), "Cu", pos="center", size="footnotesize", halo=True)
