"""M3, Chapter 7, Section 1: a phone that turns, a weight on springs between two plates, its shift against its ring, and the check."""

from _m3_07 import *

HILL, SKY, SUN = "#86A97A", "#DCEBF7", "#E9A23B"


def scene(c, x0, y0, x1, y1):
    """The picture on the screen: sky, a hill and a sun."""
    rect(c, x0, y0, x1, y1, colour=LINE, width=0.5, fill=SKY, layer=MAIN)
    n = 24
    hill = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * (0.25 + 0.22 * math.sin(math.pi * (0.15 + 0.9 * i / n)))) for i in range(n + 1)]
    c.path([(x0, y0), *hill, (x1, y0)], closed=True, color=LINE, width=0.5, fill=HILL, layer=MAIN)
    r = 0.13 * min(x1 - x0, y1 - y0)
    c.circle((x0 + 0.72 * (x1 - x0), y0 + 0.76 * (y1 - y0)), r, fill=SUN, color=LINE, width=0.5, layer=MARK)


@figure("m3-07-opening-phone-turns", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A phone twice. On the left it stands upright and shows a tall picture with a hill and a sun. On the right it lies on its side, and the picture is wide and still has "
            "the hill at the bottom. Beside each phone an arrow points down.")
def opening(c):
    page(c, FULL, 2.3)
    phone(c, 2.9, 3.2, 4.4)
    scene(c, 2.02, 1.45, 3.78, 4.95)
    phone(c, 9.6, 3.2, 4.4, angle=90)
    scene(c, 7.85, 2.32, 11.35, 4.08)
    for x in (4.9, 12.5):
        arrow(c, x, 3.9, x, 2.4, CRACK, 2.6)
        words(c, x, 4.2, "down")
    words(c, 2.9, 0.55, "upright")
    words(c, 9.6, 0.55, "on its side")


@figure("m3-07-mass-between-plates", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A weight on two springs between two fixed plates, drawn twice. Left, the axis lies level and the weight stands in the middle, 2000 nanometres from each plate. "
            "Right, the axis stands upright and the weight has moved down: 2028 nanometres to the upper plate and 1972 to the lower one.")
def between(c):
    page(c, FULL, 2.55)
    c.segment((6.7, 0.5), (6.7, 6.2), color="muted", width=0.6)
    sensor(c, 2.9, 3.4, 0, angle=90, size=1.25)
    words(c, 2.9, 6.0, "axis level")
    words(c, 1.02, 3.4, ["plate"], pos="left", gap=0)
    words(c, 4.35, 3.4, ["2000 nm", "to each plate"], pos="right", gap=0)
    words(c, 2.9, 0.55, "the pull goes across the axis")
    y, s = 3.4, 1.25
    sensor(c, 9.5, y, 20 * shift(3000) / 2e-6, size=s)
    words(c, 9.5, 6.0, "axis upright")
    arrow(c, 7.15, 4.3, 7.15, 2.7, CRACK, 2.6)
    words(c, 7.15, 4.6, "pull")
    words(c, 10.75, 4.22, ["2028 nm"], pos="right", gap=0)
    words(c, 10.75, 2.62, ["1972 nm"], pos="right", gap=0)
    words(c, 9.5, 4.92, "fixed plate")
    words(c, 9.5, 1.87, "fixed plate")
    words(c, 9.5, 0.55, "the weight is 27.6 nm lower")


@figure("m3-07-shift-against-ring", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The shift by the pull of the earth against the frequency of the ring, both in powers of ten. A straight line falls from 25 micrometres at 100 hertz to 0.025 nanometres at "
            "100 kilohertz. Marked: 2.8 micrometres at 300 hertz and 27.6 nanometres at 3 kilohertz. Dashed lines show the plate at 2 micrometres and the width of an atom.")
def ringing(c):
    page(c, FULL, 2.75)
    at = powers(c, (2.0, 1.35, 12.6, 6.0), (100, 1e5), (1e-2, 1e5), [(2, "100 Hz"), (3, "1 kHz"), (4, "10 kHz"), (5, "100 kHz")],
                [(-1, "0.1 nm"), (0, "1 nm"), (1, "10 nm"), (2, "100 nm"), (3, "1 µm"), (4, "10 µm")], "frequency of the ring", "shift", minor=False)
    c.path([at(100, shift(100) * 1e9), at(1e5, shift(1e5) * 1e9)], color=PULL, width=2.0)
    for v, w, x in ((2000, "distance of the plate, 2 µm", 12.5), (0.25, "about the width of an atom", 6.9)):
        p, q = at(100, v), at(1e5, v)
        c.path([p, q], color=CRACK, width=1.0, dash="dashed")
        words(c, x, p[1] + 0.24, w, pos="left", gap=0, colour="mutedtext")
    for f, w in ((300, "300 Hz: 2.8 µm"), (3000, "3 kHz: 27.6 nm")):
        x, y = at(f, shift(f) * 1e9)
        mark(c, x, y, "ink")
        words(c, x + 0.25, y + (0.22 if f > 1000 else 0.42), w, pos="right", gap=0)
    says(c, 13.35, 0.28, "computed")


@figure("m3-07-check-which-way-is-up", size=(FULL, 1.8), aspect="auto", kind="drawing",
        alt="Three frames P, Q and R. In each a weight hangs on two springs between an upper and a lower plate. In P the weight is near the upper plate, in Q in the middle, in R near the lower plate.")
def check(c):
    page(c, FULL, 1.8)
    for k, (name, out) in enumerate((("P", -0.72), ("Q", 0), ("R", 0.72))):
        x = 2.3 + 4.4 * k
        panel(c, x - 2.0, 0.25, x + 2.0, 4.35)
        words(c, x, 4.02, name)
        sensor(c, x, 2.05, out, size=1.05, gap=0.72)
