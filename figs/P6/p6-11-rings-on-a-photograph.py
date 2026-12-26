"""P6, Chapter 11, fig:rdf-rings. A tray with 200 beads and rings around one of them (simulated)."""

from _p6_11 import BACK, ENERGY, FULL, MARK, RED, SMALL, TRAY, WAY, dist, page, tint, tray, words

from chb.figlib import figure


@figure("p6-11-rings-on-a-photograph", size=(FULL, 3.5), kind="drawing",
        alt="A square tray with 200 round beads of one size at random places, each with a small dot in its middle. Around a "
            "red bead near the middle there are eight circles, 2 to 16 millimetres. The first three rings hold no other dot. "
            "The fourth holds one dot, the fifth none, the sixth four, the seventh two and the eighth three. On the right the "
            "same rings are drawn larger.")
def fig(c):
    page(c, FULL, 3.5)
    k = 0.068
    tray(c, 0.25, 0.4, k, TRAY, (0, 0, 120, 120), red=(RED,), dots=True)
    x, y = TRAY[RED]
    for r in range(2, 17, 2):
        c.circle((0.25 + k * x, 0.4 + k * y), k * r, color=ENERGY, width=0.7)
    m, u, v = 0.122, 11.2, 6.0
    for i, q in enumerate(TRAY):
        d = dist(q, TRAY[RED])
        if d < 17.5:
            z, hot = (u + m * (q[0] - x), v + m * (q[1] - y)), i == RED
            c.circle(z, 3 * m, color=ENERGY if hot else WAY, width=0.7, fill=tint(ENERGY if hot else WAY, 0.35 if hot else 0.78), layer=BACK)
            c.circle(z, 0.055, color=None, fill="ink", layer=MARK)
    for r in range(2, 17, 2):
        c.circle((u, v), m * r, color=ENERGY, width=0.9)
    words(c, 11.0, 2.95, "the same rings, larger")
    words(c, 11.0, 2.05, "outer edge: 16 mm", size=SMALL)
    words(c, 11.0, 1.55, "each ring: 2 mm", size=SMALL)
    c.segment((9.65, 0.75), (9.65 + 20 * k, 0.75), width=1.6)
    words(c, 9.8 + 20 * k, 0.75, "20 mm in the tray", pos="right", size=SMALL)
