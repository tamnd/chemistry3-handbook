"""E1, Chapter 11, fig:led-step-in-a-crystal. Two floors of electrons, a step between them, and one photon."""

from _e1 import MINUS, page
from _e1_11 import LIGHT, box, electron, photon, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-step-in-a-crystal", size=(FULL, 2.3), kind="energy-profile",
        alt="Two bands one above the other, the upper floor and the lower floor, with an empty height between them that is called the step. Electrons come in on "
            "the upper floor from the left. Empty places come in on the lower floor from the right. In the middle an electron falls into an empty place, and a "
            "wave of blue light goes out.")
def step(c):
    page(c, FULL, 2.3)
    x0, x1, lo, hi = 2.55, 10.35, 1.15, 3.85
    c.arrow((0.45, 0.6), (0.45, 5.3), width=1.0)
    c.text((0.6, 5.35), r"\strut energy", pos="right", gap=1)
    for y, name in ((hi, "upper floor"), (lo, "lower floor")):
        box(c, x0, y, x1, y + 0.75, fill=tint(MINUS, 0.84), color=MINUS)
        words(c, x1 + 0.2, y + 0.38, name, pos="right")
    for k in range(5):
        electron(c, (3.0 + 0.72 * k, hi + 0.38), 0.17)
    c.arrow((1.35, hi + 0.38), (2.45, hi + 0.38), color=MINUS, width=1.3)
    xs = [3.0 + 0.72 * k for k in range(4)]
    for x in xs:
        electron(c, (x, lo + 0.38), 0.17)
    for k in range(5):
        c.circle((6.45 + 0.72 * k, lo + 0.38), 0.17, fill="white", color=MINUS, width=0.9)
    x = 6.45
    electron(c, (x, hi + 0.38), 0.17)
    c.arrow((x, hi + 0.15), (x, lo + 0.62), color=MINUS, width=1.6)
    photon(c, (6.75, 2.9), (9.3, 2.9), LIGHT["blue"], waves=6)
    words(c, 9.45, 2.9, "one photon", pos="right")
    c.arrow((4.0, lo + 0.8), (4.0, hi - 0.05), color="ink", width=0.9)
    c.arrow((4.0, hi - 0.05), (4.0, lo + 0.8), color="ink", width=0.9)
    words(c, 4.15, 2.88, "the step", pos="right")
    words(c, 7.5, 5.15, "electrons come in from the left")
    words(c, 7.5, 0.6, "a ring is an empty place")
