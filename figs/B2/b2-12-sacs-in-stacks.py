"""B2, Chapter 12: where the stations of the light workshop stand."""

import math

from _b2_12 import ELECTRON, LEAF, PROTON, RED, WALL, adp, arrow, atp, electron, lines, page, panel, photon, proton, tint, tray, words

from chb.figlib import BACK, FULL, figure

H = 3.35
SAC = "#D9E4C4"


def complex_(c, x, y, w, h, name, colour):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, fill=tint(colour, 0.7), color=colour, width=1.1)
    words(c, x, y, name)


@figure("b2-12-sacs-in-stacks", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A stack of flat sacs at the left goes over into one long sac to the right. In the wall of the stack stands photosystem II, where water is split. In the free wall stand the "
            "lifting protein, photosystem I and the wheel. H+ collects in the sac and goes out through the wheel, which makes ATP outside. NADPH is made outside too.")
def sacs(c):
    page(c, FULL, H)
    # the stack
    for k in range(4):
        y = 1.05 + 0.62 * k
        c.rounded_rect(0.3, y - 0.24, 4.3, y + 0.24, 0.22, fill=tint(LEAF, 0.6 if k < 3 else 0.6), color=LEAF, width=1.0)
    # the long sac on top of it
    y0, y1 = 3.55, 5.35
    c.rounded_rect(0.3, y0, 13.15, y1, 0.4, fill=SAC, color=LEAF, width=3.2, layer=BACK)
    words(c, 6.1, 3.95, "inside the sac: much H⁺", PROTON)
    words(c, 13.1, 8.05, "outside: the stroma", "mutedtext", "left")
    lines(c, 6.9, 1.85, ["a stack: sacs lie on each other", "like coins in a roll"], "mutedtext")
    # the stations in the upper wall
    y = y1
    complex_(c, 2.1, y, 1.9, 1.0, "photosystem II", LEAF)
    complex_(c, 5.75, y, 1.5, 1.0, "lifts H⁺", WALL)
    complex_(c, 8.6, y, 1.9, 1.0, "photosystem I", LEAF)
    # the wheel
    c.rounded_rect(11.35, y - 0.32, 12.35, y + 0.32, 0.1, fill=tint(PROTON, 0.7), color=PROTON, width=1.1)
    c.segment((11.85, y + 0.32), (11.85, y + 0.75), color=PROTON, width=3)
    c.circle((11.85, y + 1.15), 0.48, fill=tint(PROTON, 0.7), color=PROTON, width=1.1)
    words(c, 11.85, y + 1.15, "wheel")
    for x in (2.0, 8.5):
        photon(c, (x - 0.9, y + 2.2), (x - 0.15, y + 0.58), RED, 3, 0.08)
    words(c, 1.9, y + 1.95, "light", RED, "right")
    words(c, 8.4, y + 1.95, "light", RED, "right")
    # electrons along the wall
    tray(c, 4.05, y, True, True, 0.24, "")
    words(c, 4.05, y + 0.52, "plastoquinone")
    arrow(c, (3.1, y), (3.72, y), ELECTRON, 1.3)
    arrow(c, (4.38, y), (4.95, y), ELECTRON, 1.3)
    arrow(c, (6.55, y - 0.3), (7.6, y - 0.3), ELECTRON, 1.3)
    electron(c, 7.05, y - 0.52)
    arrow(c, (9.45, y + 0.42), (10.0, y + 0.95), ELECTRON, 1.3)
    tray(c, 10.25, y + 1.2, True, False, 0.24, "")
    words(c, 10.2, y + 1.7, "NADPH")
    # water and H+
    words(c, 1.3, 4.45, "water")
    arrow(c, (1.55, 4.55), (1.8, 4.82), ELECTRON, 1.1)
    arrow(c, (2.5, 4.82), (2.8, 4.5), "ink", 1.0)
    words(c, 3.0, 4.4, "O₂", pos="right")
    arrow(c, (5.75, 4.82), (5.75, 4.3), PROTON, 1.6)
    for a, b in ((4.3, 4.35), (4.8, 4.62), (5.2, 4.3), (6.4, 4.55), (6.9, 4.3), (7.5, 4.6), (8.2, 4.35), (8.9, 4.6), (9.6, 4.3), (10.3, 4.6), (10.9, 4.3)):
        proton(c, a, b, 0.12)
    arrow(c, (11.35, 4.35), (11.8, 4.98), PROTON, 1.6)
    adp(c, 13.0, y + 0.55, 0.24, "")
    atp(c, 13.0, y + 1.7, 0.24, "")
    c.path([(13.0 - 0.28 * math.sin(math.pi * t), y + 0.82 + 0.55 * t) for t in [k / 12 for k in range(13)]], color="ink", width=1.0, arrow="->")
    words(c, 13.05, y + 2.05, "ATP")
    panel(c, 9.6, 1.0, 13.15, 2.7, WALL, 0.97)
    lines(c, 11.38, 1.85, ["photosystem II: in the stack", "wheel: where the wall is free"], "mutedtext")
