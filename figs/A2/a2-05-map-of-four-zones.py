"""A2, Chapter 5, fig:ifr-map-of-four-zones. The four zones on the axis. The numbers are the order of reading."""

from _a2_05 import FULL, INFRARED, WIDTH, page, text, tint

from chb.figlib import figure

H = 3.0
ZONES = ((2, 4000, 2500, "O-H, N-H, C-H", "a light ball"), (3, 2300, 2000, "triple bonds", "a very stiff spring"), (1, 1820, 1650, "C=O", "a stiff spring"),
         (4, 1500, 600, "the forest", "single bonds and bends"))


@figure("a2-05-map-of-four-zones", size=(FULL, H), kind="spectrum",
        alt="An axis from 4000 at the left to 600 at the right with four zones. The number 1 stands on the narrow zone from 1820 to 1650, 2 on the left end from 4000 to 2500, 3 on the zone from 2300 to 2000, and 4 on the forest below 1500. Arrows go from 1 to 2, to 3 and to 4.")
def zones(c):
    page(c, FULL, H)
    x = lambda v: 0.5 + (4000 - v) / 3400 * (WIDTH - 1.0)
    c.segment((x(4000), 1.2), (x(600), 1.2), width=0.7)
    for t in (4000, 3000, 2500, 2000, 1500, 1000):
        c.tick((x(t), 1.2), (0, 1), length=5)
        text(c, x(t), 1.2, str(t), pos="below", gap=4)
    text(c, WIDTH / 2, 0.32, "wavenumber in cm$^{-1}$", size="small")
    low, high, mid = 1.35, 3.6, {}
    for n, a, b, who, why in ZONES:
        first = n == 1
        c.polygon([(x(a), low), (x(b), low), (x(b), high), (x(a), high)], color=INFRARED if first else "ink", width=1.4 if first else 0.7,
                  fill=tint(INFRARED, 0.75) if first else tint("#6B7280", 0.9))
        m = mid[n] = (x(a) + x(b)) / 2
        text(c, m, 3.15, str(n), size="large", color=INFRARED if first else "ink")
        if n in (2, 4):
            text(c, m, 2.45, who, size="small")
            text(c, m, 1.9, why)
    c.segment((mid[1], high), (mid[1], 4.0), color=INFRARED, width=0.8)
    text(c, mid[1], 4.2, "C=O, a stiff spring", color=INFRARED, size="small")
    text(c, mid[3], 2.45, "C$\\equiv$C")
    text(c, mid[3], 1.95, "C$\\equiv$N")
    # the way of the eye, from 1 to 2 to 3 to 4
    for k, (p, q, h) in enumerate(((1, 2, 1.55), (2, 3, 0.95), (3, 4, 2.2))):
        y = 4.75
        a, b = mid[p], mid[q]
        a += 0.12 * (1 if q == 4 else -1) if p != 2 else 0.15
        b += {2: 0.0, 3: -0.12, 4: 0.0}[q]
        pts = [(a + (b - a) * t / 40, y + h * 4 * (t / 40) * (1 - t / 40)) for t in range(41)]
        c.path(pts, color="ink", width=1.0, arrow="->")
