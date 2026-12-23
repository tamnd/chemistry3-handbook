"""E1, Chapter 4, fig:sun-catch. A filter molecule catches a photon, holds it for an instant, shakes and is back."""

import math

from _e1_04 import BACK, OCR, UVB, lines, page, photon, polar, quad, say, tint

from chb.figlib import FILL, FULL, figure


def molecule(c, p, r, colour=OCR, fill=None, turn=0):
    """A sign for a flat molecule: two rings and a bridge."""
    for m in (-1, 1):
        q = polar(p, turn, 1.35 * r * m)
        c.path([polar(q, turn + 30 + 60 * k, 0.7 * r) for k in range(6)], closed=True, color=colour, width=1.4, fill=fill or tint(colour, 0.7), layer=FILL)
    c.segment(polar(p, turn, -0.75 * r), polar(p, turn, 0.75 * r), color=colour, width=1.4)


@figure("e1-04-catch-and-warm", size=(FULL, 2.35), kind="story",
        alt="Four pictures. A wave of UVB runs to a molecule. The molecule has caught it and is bright. The molecule shakes, and the shaking goes into the cream around it. The molecule is as it was, "
            "ready for the next photon, and an arrow leads back to the start.")
def story(c):
    page(c, FULL, 2.35)
    w = 3.05
    for k in range(4):
        x = 0.15 + 3.38 * k
        quad(c, x, 2.35, x + w, 5.0, fill="#FBFAF6", colour="muted", width=0.6, layer=BACK)
        say(c, x + 0.3, 4.7, str(k + 1), "mutedtext")
        if k < 3:
            c.arrow((x + w + 0.03, 3.65), (x + 3.35, 3.65), width=1.2)
    m = [0.15 + 3.38 * k + w / 2 for k in range(4)]
    photon(c, (m[0] - 1.05, 4.6), (m[0] - 0.05, 3.55), UVB, 0.11, 5, 1.5)
    molecule(c, (m[0], 3.05), 0.5)
    c.circle((m[1], 3.55), 1.05, color=None, fill="#FDE9A8", layer=BACK)
    molecule(c, (m[1], 3.55), 0.5, fill="#FCD34D")
    molecule(c, (m[2], 3.65), 0.5, turn=8)
    for s in (-1, 1):
        for r in (1.18, 1.36):
            c.path([(m[2] + s * r * math.cos(math.radians(a)), 3.65 + 0.75 * r * math.sin(math.radians(a))) for a in range(-32, 33, 8)], color="#C2410C", width=1.3)
    molecule(c, (m[3], 3.55), 0.5)
    for x, t in zip(m, (("a photon", "arrives"), ("the molecule", "has its energy"), ("it shakes, and the", "cream gets warm"), ("it is as before", "and can go on")), strict=True):
        lines(c, x, 1.95, t)
    c.path([(m[3], 1.2), (m[3], 0.6), (m[0], 0.6)], color="ink", width=1.2)
    c.arrow((m[0], 0.6), (m[0], 1.2), width=1.2)
    say(c, 0.5 * (m[0] + m[3]), 0.25, "again and again")
