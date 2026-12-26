"""B2, Chapter 12: the times at the centre."""

from _b2_12 import ELECTRON, RED, arrow, page, panel, words

from chb.figlib import FULL, figure

H = 2.1


@figure("b2-12-parted-before-lost", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line of time in powers of ten, from one picosecond to one microsecond. The first station has the electron at 3 picoseconds, the third one at 250 picoseconds. "
            "Glow and heat of a lonely chlorophyll come after some nanoseconds.")
def race(c):
    page(c, FULL, H)
    x = lambda p: 0.7 + 2.05 * (p + 12)
    y = 1.6
    c.arrow((0.5, y), (13.3, y), color="ink", width=1.0)
    for p, t in ((-12, "1 ps"), (-11, "10 ps"), (-10, "100 ps"), (-9, "1 ns"), (-8, "10 ns"), (-7, "100 ns"), (-6, "1 µs")):
        c.segment((x(p), y - 0.1), (x(p), y + 0.1), color="ink", width=0.9)
        words(c, x(p), y - 0.42, t)
    words(c, 6.9, 0.5, "time after the photon", "mutedtext")
    a, b = x(-12 + 0.477), x(-10 + 0.398)
    panel(c, 0.5, 3.0, 3.1, 4.6, ELECTRON, 0.9)
    words(c, 1.8, 4.15, "3 ps")
    words(c, 1.8, 3.5, "first neighbour", ELECTRON)
    arrow(c, (a, 2.95), (a, y + 0.15), ELECTRON, 1.6)
    panel(c, 4.35, 3.0, 6.95, 4.6, ELECTRON, 0.9)
    words(c, 5.65, 4.15, "250 ps")
    words(c, 5.65, 3.5, "next station", ELECTRON)
    arrow(c, (b, 2.95), (b, y + 0.15), ELECTRON, 1.6)
    c.polygon([(x(-9) + 0.45, y + 0.16), (x(-8) + 0.45, y + 0.16), (x(-8) + 0.45, y + 0.42), (x(-9) + 0.45, y + 0.42)], fill="#FCA5A5", color=RED, width=0.8)
    panel(c, 7.75, 3.0, 12.4, 4.6, RED, 0.92)
    words(c, 10.07, 4.15, "some nanoseconds")
    words(c, 10.07, 3.5, "glow and heat, if nobody comes", RED)
    arrow(c, (x(-8.35), 2.95), (x(-8.35), y + 0.5), RED, 1.6)
    words(c, 13.3, 5.0, "the charges are parted first", "mutedtext", "left")
