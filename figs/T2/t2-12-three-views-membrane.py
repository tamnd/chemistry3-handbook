"""T2, Chapter 12, fig:mbr-three-views-membrane. A membrane as a thing, as particles and as a line."""

from _t2 import BACK, GREY, MARK, MOLECULES, STILL, WATER, page, tint, words
from _t2_01 import graph
from _t2_12 import SALT, drop, fluid, ion, ring, scatter, spiral

from chb.figlib import FULL, figure


@figure("t2-12-three-views-membrane", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: a tube with a rolled sheet and three arrows. What the particles do: small water particles "
            "inside a skin, and salt particles that stay in front of it. How much comes through: a straight line that crosses zero "
            "at 26 bar.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.1, "what you see"), (6.6, "what the particles do"), (11.1, "how much comes through")):
        words(c, x, 7.0, name)
    # a roll in a tube
    ring(c, 3.35, 3.9, 0.45, 1.0, color="ink", width=1.0)
    c.polygon([(0.95, 2.9), (3.35, 2.9), (3.35, 4.9), (0.95, 4.9)], fill=tint(GREY, 0.85), color=None, width=0, layer=BACK)
    c.segment((0.95, 2.9), (3.35, 2.9), color="ink", width=1.0)
    c.segment((0.95, 4.9), (3.35, 4.9), color="ink", width=1.0)
    ring(c, 0.95, 3.9, 0.45, 1.0, 90, 270, color="ink", width=1.0, fill=tint(GREY, 0.85))
    spiral(c, 3.35, 3.9, 0.16, 0.95, 4, flat=0.45, color=STILL, width=0.9)
    c.arrow((1.2, 6.1), (1.2, 5.05), color=WATER, width=1.6)
    words(c, 1.4, 5.8, "sea water", pos="right", colour=WATER)
    c.arrow((3.4, 3.9), (4.35, 3.9), color=MOLECULES, width=1.6)
    words(c, 3.5, 2.3, "fresh water", colour=MOLECULES)
    c.arrow((2.3, 2.8), (2.3, 1.75), color=SALT, width=1.6)
    words(c, 2.3, 1.35, "brine", colour=SALT)
    # particles
    fluid(c, 4.95, 1.6, 6.3, 6.3, 0.85)
    fluid(c, 7.1, 1.6, 8.35, 6.3, 0.92)
    c.polygon([(6.3, 1.6), (7.1, 1.6), (7.1, 6.3), (6.3, 6.3)], fill=tint(STILL, 0.75), color=STILL, width=0.8, layer=BACK)
    for p in scatter(4, 5.1, 1.8, 6.15, 6.1, 30, 0.26):
        drop(c, *p, r=0.07)
    for p in ((5.5, 2.4), (5.9, 3.5), (5.35, 4.4), (5.95, 5.2), (5.45, 5.75)):
        ion(c, *p, r=0.12)
    for p in ((6.45, 2.3), (6.5, 3.3), (6.45, 4.2), (6.5, 5.4), (6.7, 2.9), (6.72, 4.7), (6.92, 3.8)):
        drop(c, *p, r=0.07)
    for p in scatter(8, 7.3, 1.8, 8.2, 6.1, 22, 0.27):
        drop(c, *p, r=0.07)
    words(c, 6.7, 1.15, "the skin", colour=STILL)
    words(c, 5.45, 0.7, "salt stays", colour=SALT)
    # the line
    g = graph(c, (9.9, 1.6, 12.9, 6.0), (0, 60), (-30, 40), [0, 30, 60], [-20, 0, 20, 40], "pressure in bar", "L/(m² h)", low=0.8, high=0.35)
    c.segment(g(0, 0), g(60, 0), color=GREY, width=0.7)
    c.path([g(0, -26), g(60, 34)], color=WATER, width=1.9)
    c.circle(g(26, 0), 0.09, fill=SALT, color=SALT, layer=MARK)
    words(c, *g(29, -9), "26 bar", pos="right", colour=SALT)
