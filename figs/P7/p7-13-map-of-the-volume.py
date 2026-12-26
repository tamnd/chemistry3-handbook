"""P7, Chapter 13, fig:pwr-map-of-the-volume. A cell at work with the chapters at their places."""

import math

from _p7_13 import BACK, MARK, METAL, STRUT, WATER, box, electron, ion, lamp, page, tint

from chb.figlib import FULL, figure

NAMES = (("1", "ions carry the current"), ("2", "steps of voltage"), ("3", "a cloud round each ion"), ("4", "a layer at the metal"), ("5", "volts at rest"), ("6", "heat and entropy"), ("7", "the step"), ("8", "the wall"),
         ("9", "the way"), ("10", "volts up and down"), ("11", "a small wave"), ("12", "rust"), ("13", "the whole box"), ("14", "one electrode"))


def badge(c, x, y, n):
    c.circle((x, y), 0.25, color="accent", width=0.9, fill="white", layer=MARK)
    c.text((x, y), n)


@figure("p7-13-map-of-the-volume", size=(FULL, 3.5), kind="drawing",
        alt="A cell with two electrodes, a wall between them, ions in the liquid and a lamp in the wire above. Numbers from 1 to 14 stand at places of the cell: 1 at a moving ion, 3 at the cloud of an ion, 4 and 7 at the metal, 8 at the wall, 9 in the liquid in front of the metal, 5 at the meter. A list at the right "
            "gives each number its name.")
def volume(c):
    page(c, FULL, 3.5)
    y0, y1 = 1.0, 4.9
    box(c, 0.6, y0 - 0.25, 7.9, 8.3, colour="muted", width=0.8)
    badge(c, 7.35, 7.8, "13")
    box(c, 1.2, y0, 7.3, y1, colour=None, fill=tint(WATER, 0.85), layer=BACK)
    for a, b in ((1.2, 1.75), (6.75, 7.3)):
        box(c, a, y0, b, y1 + 0.4, colour=METAL, fill=tint(METAL, 0.55))
    box(c, 4.05, y0, 4.45, y1, colour="muted", fill="white", width=0.7)
    c.path([(1.47, y1 + 0.4), (1.47, 7.1), (7.02, 7.1), (7.02, y1 + 0.4)], width=1.0)
    lamp(c, 5.4, 7.1, 0.3)
    electron(c, 2.1, 7.1, 0.15)
    c.arrow((2.35, 7.1), (3.05, 7.1), width=1.3, layer=MARK)
    # the meter across, with waves on it
    c.path([(1.47, 6.05), (3.6, 6.05)], width=0.8)
    c.path([(4.9, 6.05), (7.02, 6.05)], width=0.8)
    box(c, 3.6, 5.65, 4.9, 6.45, fill="white", layer=MARK)
    c.text((4.25, 6.05), "V")
    badge(c, 2.7, 6.05, "5")
    badge(c, 5.45, 6.05, "10")
    badge(c, 6.15, 6.05, "11")
    # ions
    ion(c, 2.95, 1.75, 1, 0.19, name="")
    c.arrow((3.2, 1.75), (4.95, 1.75), width=1.3, layer=MARK)
    badge(c, 5.35, 1.75, "1")
    ion(c, 5.4, 3.95, 1, 0.19, name="")
    for k in range(6):
        t = math.radians(60 * k + 15)
        ion(c, 5.4 + 0.52 * math.cos(t), 3.95 + 0.52 * math.sin(t), -1, 0.12, name="") if k % 2 else c.circle((5.4 + 0.52 * math.cos(t), 3.95 + 0.52 * math.sin(t)), 0.08, width=0.5, fill="white", layer=MARK)
    badge(c, 5.4, 3.0, "3")
    for k in range(7):
        c.circle((1.88, 1.25 + 0.55 * k), 0.1, width=0.6, color="#1D4ED8", fill=tint("#1D4ED8", 0.5), layer=MARK)
    badge(c, 2.3, 4.6, "4")
    electron(c, 1.47, 3.35, 0.13)
    c.arrow((1.62, 3.35), (2.3, 3.35), width=1.3, color="accent", layer=MARK)
    badge(c, 2.65, 3.35, "7")
    c.arrow((3.75, 2.5), (2.15, 2.5), width=1.3, color="#C2410C", layer=MARK)
    badge(c, 3.45, 2.85, "9")
    badge(c, 4.25, 4.35, "8")
    badge(c, 6.35, 2.4, "2")
    c.segment((6.55, 2.55), (6.75, 2.75), width=0.8, layer=MARK)
    badge(c, 1.47, 1.5, "12")
    badge(c, 7.02, 3.9, "14")
    badge(c, 3.5, 7.75, "6")
    c.text((3.8, 7.75), STRUT + "warmth", pos="right", gap=1)
    for k, (n, words) in enumerate(NAMES):
        y = 8.2 - 0.565 * k
        c.text((8.95, y), STRUT + n, pos="left", gap=0)
        c.text((9.15, y), STRUT + words, pos="right", gap=0)
