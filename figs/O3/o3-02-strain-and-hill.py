"""O3, Chapter 2: strain and hill."""

from _o3_02_draw import FULL, page, FREE, LARGE_RING, math, np, rise, SMALL_RING, words, figure


@figure("o3-02-strain-and-hill", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Two hills beside each other on one scale. The propellane starts 427 kilojoules per mole above its free groups "
            "and climbs 115. Cyclopropane starts 115 above its free groups and climbs 274. After each pass the curve goes "
            "down.")
def strain_and_hill(c):
    page(c, FULL, 2.9)
    y = lambda e: 1.1 + 0.0098 * e
    c.segment((0.3, y(0)), (13.1, y(0)), color=FREE, width=1.2, dash="dashed")
    for x, s, h, end, name in ((0.6, 427, 115, 300, "[1.1.1]propellane"), (7.2, 115, 274, 35, "cyclopropane")):
        c.segment((x, y(s)), (x + 1.6, y(s)), color=SMALL_RING, width=2.0)
        t = np.linspace(0, 1, 60)
        up = s + h * np.sin(math.pi / 2 * t) ** 2
        down = s + h - (s + h - end) * np.sin(math.pi / 2 * t) ** 2
        c.path([(x + 1.6 + 1.5 * a, y(b)) for a, b in zip(t, up)] + [(x + 3.1 + 1.6 * a, y(b)) for a, b in zip(t, down)], color="ink", width=1.4)
        c.segment((x + 1.6, y(s)), (x + 3.4, y(s)), color="muted", width=0.6, dash="dotted")
        rise(c, x + 0.8, y(0), y(s), f"strain {s}", SMALL_RING)
        rise(c, x + 3.1, y(s), y(s + h), "", LARGE_RING)
        words(c, x + 3.1, y(s + h) + 0.28, f"hill {h}", LARGE_RING)
        words(c, x + 2.6, 0.7, name)
    words(c, 6.45, y(0) + 0.26, "free groups", FREE)
    words(c, 0.3, 6.95, "kJ/mol, one scale", "mutedtext", pos="right")
