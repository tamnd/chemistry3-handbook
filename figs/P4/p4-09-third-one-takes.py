"""P4, Chapter 9, fig:alo-third-one-takes. A valley without a hill: two that meet roll out again, and a third one that takes energy keeps them there."""

from _p4_09 import FORMED, FULL, HOT, INK, M, SMALL, card, math, page, text, tint

from chb.figlib import figure

H = 2.7
E = 0.55                                                   # the energy that the two bring, above the level "far apart"


def valley(q):
    """The energy of two atoms at the distance q (a form of Morse, depth 3.2)."""
    return 3.2 * ((1 - math.exp(-1.5 * (q - 1))) ** 2 - 1)


def meets(e, lo, hi):
    """The distance between lo and hi at which the valley has the height e."""
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (valley(mid) - e) * (valley(lo) - e) > 0 else (lo, mid)
    return lo


LOW = -1.7
assert valley(1) == -3.2 and abs(valley(meets(E, 0.3, 1)) - E) < 1e-6 and meets(LOW, 1, 4) < 2


@figure("p4-09-third-one-takes", size=(FULL, H), kind="energy-profile",
        alt="Two pictures of the energy of two atoms against their distance. Both show a deep valley and no hill before it. Left, a ball comes in from the right a little above the level of the far atoms, goes to the steep wall "
            "and out again at the same height. Right, an arrow to a partner M takes energy away, and the ball stays in the valley below the level of the far atoms.")
def third(c):
    page(c, FULL, H)
    for i, x0 in enumerate((0.3, 6.85)):
        card(c, x0, 0.3, x0 + 6.25, 6.7)
        text(c, x0 + 3.1, 6.3, ("Nobody takes the energy.", "A third one takes a part.")[i], INK, size=SMALL)

        def at(q, e, x0=x0):
            return x0 + 0.95 + (q - 0.3) * 1.27, 4.55 + 0.85 * e

        c.arrow((x0 + 0.6, 1.0), (x0 + 0.6, 5.7), color=INK, width=0.9)
        c.arrow((x0 + 0.6, 1.0), (x0 + 5.9, 1.0), color=INK, width=0.9)
        text(c, x0 + 0.72, 5.85, "energy", INK, "right", gap=0, size=SMALL)
        text(c, x0 + 5.85, 0.66, "distance", INK, "left", gap=0, size=SMALL)
        c.segment(at(0.9, 0), at(4.1, 0), color="muted", width=0.6, dash="dashed")
        qs = [0.56 + 0.02 * k for k in range(178)]
        c.path([at(q, valley(q)) for q in qs if valley(q) < 1.0], color=FORMED, width=2.0)
        wall = meets(E, 0.3, 1)
        if i == 0:
            c.arrow(at(3.8, E + 0.12), at(wall + 0.1, E + 0.12), color=HOT, width=1.2)
            c.arrow(at(wall + 0.1, E - 0.18), at(3.8, E - 0.18), color=HOT, width=1.2)
            c.circle(at(3.98, E), 0.14, n=40, color=HOT, fill=tint(HOT, 0.4))
            text(c, *at(2.6, E + 0.55), "in, and out again", HOT, size=SMALL)
        else:
            c.arrow(at(3.8, E), at(1.35, E), color=HOT, width=1.2)
            c.circle(at(3.98, E), 0.14, n=40, color=HOT, fill=tint(HOT, 0.4))
            c.arrow(at(1.17, E), at(1.17, LOW + 0.2), color=M, width=1.6)
            a, b = meets(LOW, 0.3, 1), meets(LOW, 1, 4)
            c.segment(at(a, LOW), at(b, LOW), color=HOT, width=1.4)
            c.circle(at(1.17, LOW), 0.14, n=40, color=HOT, fill=tint(HOT, 0.4))
            text(c, *at(1.3, -0.62), "to M", M, "right", gap=0, size=SMALL)
            text(c, *at(2.1, LOW), "The two stay.", HOT, "right", gap=0, size=SMALL)
