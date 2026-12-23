"""S13, Chapter 9, fig:mos-moseley-setup. The way of the X-rays from the metal to the plate, seen from above."""

import math

from _s13 import electron, page
from _s13_09 import AMBER, BLUE, GREY, PLUM, RED, TEAL

from chb.figlib import FULL, figure, tint


def ahead(p, degrees, length):
    a = math.radians(degrees)
    return p[0] + length * math.cos(a), p[1] + length * math.sin(a)


@figure("s13-09-moseley-setup", size=(FULL, 2.65), kind="apparatus",
        alt="A plan from above. In a glass tube, fast electrons fly down to one of four metals on a small carriage. X-rays leave to the right, go through a thin slit in a wall and reach a crystal. "
            "Two beams leave the crystal in slightly different directions and make two dark lines on a photographic plate.")
def plan(c):
    page(c, FULL, 2.65)
    c.rounded_rect(0.2, 1.05, 5.5, 5.85, 0.8, color="ink", width=1.4, fill=tint(TEAL, 0.93))
    c.text((2.85, 5.95), "glass tube with no air in it", pos="above", gap=1)
    c.rounded_rect(2.55, 5.25, 3.45, 5.55, 0.05, color="ink", width=1.0, fill=GREY)
    for k, x in enumerate((2.75, 3.0, 3.25)):
        y = 4.85 - 0.35 * k
        electron(c, x, y, 0.11)
        c.arrow((x, y - 0.18), (x, y - 1.05), color=BLUE, width=0.9)
    c.text((2.45, 4.35), "electrons", pos="left", color=BLUE, gap=0)
    for k, name in enumerate(("Fe", "Co", "Ni", "Cu")):
        x, hit = 1.4 + 0.8 * k, name == "Ni"
        c.polygon([(x - 0.33, 2.2), (x + 0.33, 2.2), (x + 0.33, 2.75), (x - 0.33, 2.75)], fill=tint(AMBER, 0.45 if hit else 0.8), color=AMBER, width=1.2 if hit else 0.7)
        c.label((x, 2.475), rf"\mathrm{{{name}}}", pos="center", size="footnotesize", tick=True)
    c.segment((0.9, 2.1), (4.3, 2.1), color="ink", width=2.0)
    c.text((2.6, 1.98), "carriage with metals", pos="below", gap=1)
    out, up = (3.0, 2.77), 13.0
    bend = ahead(out, up, 6.7)
    c.segment(out, bend, color=RED, width=1.6)
    s = ahead(out, up, 3.65)
    for a, b in ((-1.6, -0.09), (0.09, 1.6)):
        c.segment((s[0], s[1] + a), (s[0], s[1] + b), color="ink", width=2.6)
    c.text((s[0], s[1] + 1.7), "slit", pos="above", gap=0)
    c.text((7.7, 3.55), "X-rays", pos="below", gap=1, color=RED)
    u, v = ahead(bend, -11, 1.35), ahead(bend, 169, 1.35)
    c.polygon([u, v, ahead(v, 79, 0.45), ahead(u, 79, 0.45)], fill=tint(PLUM, 0.75), color=PLUM, width=1.0)
    c.text((bend[0] + 0.1, bend[1] + 0.7), "crystal", pos="above", color=PLUM, gap=2)
    weak, strong = ahead(bend, -31, 3.0), ahead(bend, -45, 3.0)
    for e, w in ((weak, 0.9), (strong, 1.6)):
        c.segment(bend, e, color=RED, width=w)
        c.circle(e, 0.09, color="ink", fill="ink", width=0.4)
    d = math.dist(weak, strong)
    n = ((weak[0] - strong[0]) / d, (weak[1] - strong[1]) / d)
    c.segment((weak[0] + 0.55 * n[0], weak[1] + 0.55 * n[1]), (strong[0] - 0.55 * n[0], strong[1] - 0.55 * n[1]), color="ink", width=3.2)
    c.text((12.0, 1.5), "photographic plate", pos="below", gap=0)
    c.text((9.55, 2.65), "one direction for", pos="left", gap=0, color=RED)
    c.text((9.55, 2.2), "each wavelength", pos="left", gap=0, color=RED)
