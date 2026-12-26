"""B1, Chapter 7, fig:enz-summary. The chapter on one card: the profile, the pocket, the four acts."""

import math

from _b1 import MINUS, PLUS, POLAR, PROTEIN, RIGHT, STRUT, badge, page, tint
from _b1_07 import GREY, bend, frame, way
from chb.figlib import FULL, figure


@figure("b1-07-summary-enzyme", size=(FULL, 2.9), kind="map",
        alt="Three parts. First, two curves with the same ends, and the green one, with the enzyme, has the lower top. Second, a pocket with four places around a "
            "substrate: an oily one, a polar one, a plus and a minus. Third, a ring of four acts of the triad: serine attacks, the first piece leaves, "
            "water comes, the second piece leaves, and then serine is free again.")
def draw(c):
    page(c, FULL, 2.9)
    for x, w, words in ((0.15, 4.3, "same ends, lower top"), (4.6, 3.6, "many weak contacts"), (8.35, 4.95, "four acts")):
        c.rounded_rect(x, 0.15, x + w, 7.2, 0.15, color="light", width=0.9)
        c.text((x + w / 2, 6.8), STRUT + words)

    def at(a, e):
        return 0.75 + a, 2.6 + 0.036 * e
    frame(c, 0.6, 1.35, 3.6, 4.9)
    c.path(way([(0.3, 0), (1.7, 88), (3.1, -14)], at), color=GREY, width=1.8)
    c.path(way([(0.3, 0), (0.85, -10), (1.7, 38), (3.1, -14)], at), color=RIGHT, width=2.3)
    c.arrow(at(1.7, 84), at(1.7, 42), color="accent", width=1.4)
    c.label(at(0.22, 0), r"\mathrm{S}", pos="above", gap=5)
    c.label(at(3.2, -14), r"\mathrm{P}", pos="above", gap=5)
    # the pocket
    m = (6.4, 3.75)
    c.circle(m, 1.62, n=80, fill=tint(PROTEIN, 0.75), color=PROTEIN, width=0.9)
    c.circle(m, 1.1, n=80, fill="white", color=PROTEIN, width=0.7)
    c.polygon([(m[0] + 0.42 * math.cos(math.radians(60 * k)), m[1] + 0.42 * math.sin(math.radians(60 * k))) for k in range(6)], fill=tint("#374151", 0.8),
              color="#374151", width=1.2)
    for a, kind in ((60, "oily"), (150, "polar"), (240, "plus"), (330, "minus")):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((m[0] + 0.5 * u[0], m[1] + 0.5 * u[1]), (m[0] + 1.08 * u[0], m[1] + 1.08 * u[1]), color="mutedtext", width=1.4, dash="dotted")
        badge(c, kind, m[0] + 1.36 * u[0], m[1] + 1.36 * u[1], 0.22)
    c.text((m[0], 1.35), STRUT + "they hold the top", color="mutedtext")
    c.text((m[0], 0.9), STRUT + "best of all", color="mutedtext")
    # the four acts as a ring
    m = (10.82, 3.75)
    ACTS = [("1", "Ser attacks", 90), ("2", "piece one leaves", 0), ("3", "water comes", 270), ("4", "piece two leaves", 180)]
    r = 1.12
    for name, words, a in ACTS:
        p = (m[0] + r * math.cos(math.radians(a)), m[1] + r * math.sin(math.radians(a)))
        c.circle(p, 0.27, fill=tint(PROTEIN, 0.75), color=PROTEIN, width=1.0)
        c.text(p, STRUT + name)
        s, e = math.radians(a - 18), math.radians(a - 72)
        bend(c, (m[0] + r * math.cos(s), m[1] + r * math.sin(s)), (m[0] + r * math.cos(e), m[1] + r * math.sin(e)), 0.13, colour="ink", width=1.2)
    c.text((m[0], m[1] + r + 0.65), STRUT + "Ser attacks")
    c.text((m[0], m[1] - r - 0.65), STRUT + "water comes")
    for s, words in ((-1, ("piece 2", "leaves")), (1, ("piece 1", "leaves"))):
        for k, w in enumerate(words):
            c.text((m[0] + s * 1.9, m[1] - 0.6 - 0.42 * k), STRUT + w)
    for k, (w, colour) in enumerate((("Ser", POLAR), ("His", POLAR), ("Asp", MINUS))):
        c.text((m[0], m[1] + 0.45 - 0.45 * k), STRUT + w, color=colour)
