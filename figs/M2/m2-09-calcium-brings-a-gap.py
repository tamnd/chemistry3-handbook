"""One calcium ion comes in, two sodium ions go out, and one place stays empty."""

from _m2_vac import *

S = 0.78


@figure("m2-09-calcium-brings-a-gap", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left: a perfect layer of salt in which two sodium ions have a ring. In the middle: one calcium ion goes in, two sodium ions go out. Right: a calcium ion sits on one of the two places, and the other place is empty. The calcium counts as plus one and the empty place as minus one.")
def calcium(c):
    page(c, FULL, 2.2)
    a = layer(c, 0.65, 1.2, 6, 5, S)
    b = layer(c, 9.05, 1.2, 6, 5, S, faults={(2, 2): "Ca2+", (4, 2): None})
    for p in ((2, 2), (4, 2)):
        c.circle(a(*p), 0.44 * S, color="ink", width=2.0)
    ion(c, 5.75, 3.85, "Ca2+", 0.95, letters=True)
    arrow(c, (6.25, 3.85), (7.9, 3.85), width=1.8)
    words(c, 6.95, 4.35, "one goes in")
    ion(c, 7.35, 2.15, "Na+", 0.95, letters=True)
    ion(c, 8.05, 2.15, "Na+", 0.95, letters=True)
    arrow(c, (5.3, 2.15), (6.9, 2.15), width=1.8)
    words(c, 6.55, 1.55, "two go out")
    c.text((b(2, 2)[0], 0.42), "$+1$", color=OTHER)
    c.text((b(4, 2)[0], 0.42), "$-1$", color=POS)
    words(c, 0.65, 0.42, "ideal crystal", "right", "mutedtext")
    words(c, b(0, 0)[0] - 0.3, 0.42, "counts as", "right", INK2)
