"""Q1, Chapter 8, fig:hli-error-less-charge-in-the-nucleus. A nucleus without a piece, crossed out, and a whole nucleus with a partner in front of it."""

from _q1_08 import FILL, INK, NEAR, NIGHT, PUSH, SQUARE, cards, cloud, cross, electron, math, nucleus, np, page, text, tint

from chb.figlib import figure

H = 2.8


@figure("q1-08-error-less-charge-in-the-nucleus", size=(NEAR, H), kind="drawing",
        alt="Left, with the words not this and crossed out: two protons, and a piece is cut out of one of them. An electron looks at it from the right. Right, with the words but this: a nucleus with two whole protons in the cloud of a partner, and an electron at the right. "
            "The dark part of the cloud, nearer to the nucleus than the electron, pushes against the pull.")
def wrong(c):
    page(c, NEAR, H)
    (a, b), w = cards(c, H, NEAR)
    y, r = 3.75, 0.55
    x = a + 2.0
    c.circle((x - 0.92 * r, y), r, n=60, color="white", fill=NIGHT, width=0.6)
    ts = np.radians(np.linspace(60, 300, 60))
    m = np.array([x + 0.92 * r, y])
    c.path([m, *[m + r * np.array([-math.cos(t - math.pi), math.sin(t - math.pi)]) for t in ts]], closed=True, color="white", fill=NIGHT, width=0.6, layer=1)
    for p in (x - 0.92 * r, x + 0.75 * r):
        c.segment((p - 0.2, y), (p + 0.2, y), color="white", width=1.6)
        c.segment((p, y - 0.2), (p, y + 0.2), color="white", width=1.6)
    electron(c, a + 4.7, y, 0.2)
    text(c, a + w / 2, 0.75, "a nucleus with 1.69 protons", INK)
    cross(c, a + 0.5, 1.3, a + w - 0.5, 6.0)
    x = b + 2.6
    cloud(c, x, y, 1.6875, 2.0, far=0.03, dark=0.75, color=SQUARE)
    c.circle((x, y), 1.25, n=90, color=SQUARE, fill=tint(SQUARE, 0.6), width=0.8, layer=FILL)
    nucleus(c, x, y, r=0.2)
    p = np.array([x + 1.25, y])
    electron(c, *p, 0.2)
    c.arrow((p[0] - 0.05, y + 0.42), (p[0] - 0.85, y + 0.42), color=NIGHT, width=1.8)
    c.arrow((p[0] + 0.05, y + 0.42), (p[0] + 0.55, y + 0.42), color=PUSH, width=1.8)
    text(c, b + w / 2, 0.75, "two protons, and a partner", INK)
