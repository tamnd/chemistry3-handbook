"""A2, Chapter 5, fig:ifr-error-bond-breaks. The wrong picture of a C=O that light lifts over the edge, and two energies on one scale."""

import math

from _a2 import cross
from _a2_05 import FULL, GREY, INFRARED, WIDTH, ball, page, text, tint

from chb.figlib import figure

H = 3.0
PACKET, BOND = 119627 * 1715 / 1e7, 804
assert round(PACKET, 1) == 20.5


@figure("a2-05-error-bond-breaks", size=(FULL, H), kind="energy-profile",
        alt="Left, crossed out: a valley with a flat edge, and a wavy arrow that lifts a pair of atoms from the floor over the edge, where they part. Right, two bars on one scale: the packet with 20.5, nearly too low to see, and the bond with 804 kilojoules per mole.")
def breaks(c):
    page(c, FULL, H)
    # left: the wrong picture
    low, edge = 1.6, 5.5
    pts = []
    for i in range(121):
        t = -0.42 + 3.6 * i / 120
        pts.append((1.6 + 1.45 * t, low + (edge - low) * (1 - math.exp(-1.7 * t)) ** 2))
    c.path([p for p in pts if p[1] < 6.6], width=1.5)
    for y, half in ((low + 0.45, 0.33), (edge + 0.75, 0.0)):
        x = 1.6 if half else 4.6
        gap = half or 0.8
        if half:
            c.segment((x - gap, y - 0.06), (x + gap, y - 0.06), width=1.2)
            c.segment((x - gap, y + 0.06), (x + gap, y + 0.06), width=1.2)
        ball(c, x - gap, y, "C", 0.26)
        ball(c, x + gap, y, "O", 0.26)
    wave = [(2.35 + 0.42 * t + 0.13 * math.sin(2 * math.pi * 6 * t), low + 0.9 + 3.05 * t) for t in (k / 120 for k in range(113))]
    c.path(wave, color=INFRARED, width=1.4)
    c.arrow(wave[-1], (3.0, edge + 0.55), color=INFRARED, width=1.4)
    text(c, 4.9, 3.3, "1715", color=INFRARED, size="small")
    cross(c, 4.9, 2.2, 0.45, width=3.0)
    text(c, 3.0, 0.5, "wrong: the bond breaks", size="small")
    c.segment((7.0, 0.9), (7.0, 6.9), color="muted", width=0.6)
    # right: the two energies at one scale
    foot, top = 1.3, 6.4
    y = lambda e: foot + e / 850 * (top - foot)
    c.arrow((8.6, foot), (8.6, top + 0.35), width=0.8)
    for e in range(0, 801, 200):
        c.tick((8.6, y(e)), (1, 0), length=5)
        text(c, 8.6, y(e), str(e), pos="left", gap=5)
    text(c, 7.4, 7.15, "energy in kJ/mol", pos="right", gap=0, size="small")
    c.segment((8.6, foot), (WIDTH - 0.2, foot), width=0.8)
    for x, e, words, ink in ((9.9, PACKET, "20.5", INFRARED), (12.1, BOND, "804", "ink")):
        c.polygon([(x - 0.5, foot), (x + 0.5, foot), (x + 0.5, y(e)), (x - 0.5, y(e))], color=ink, fill=ink if ink == INFRARED else tint(GREY, 0.6), width=0.8)
        text(c, x, y(e) + 0.3, words, color=ink, size="small")
    text(c, 9.9, 0.9, "to swing")
    text(c, 12.1, 0.9, "to break")
