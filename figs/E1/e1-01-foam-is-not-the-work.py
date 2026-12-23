"""E1, Chapter 1, fig:soa-foam. A basin with foam, a plate under the water, and one wall of the foam enlarged."""

from _e1 import page, solid, surfactant, water
from _e1_01 import CREAM, FAT, STRUT, TAIL, WATER, foam, tint
from _e1_tails import coat

from chb.figlib import FILL, figure


@figure("e1-01-foam-is-not-the-work", size=(4.77, 2.9), kind="drawing",
        alt="A basin with a hill of foam on the water. On its ground lies a plate with a film of fat, and three small drops of fat with coats float above it. "
            "A round window shows one wall of the foam: a thin layer of water with a row of soap on each side, heads in the water and tails in the air.")
def foam_is_not_the_work(c):
    page(c, 4.77, 2.9)
    water(c, 0.55, 0.5, 6.55, 4.1)
    c.path([(0.45, 5.4), (0.45, 0.4), (6.65, 0.4), (6.65, 5.4)], color="ink", width=1.4)
    foam(c, 0.6, 6.5, 4.05, 5.5, 0.27, 2)
    solid(c, 1.4, 0.75, 5.8, 1.05)
    c.path([(1.4, 1.05), (3.6, 1.05), (3.6, 1.25), (1.4, 1.25)], closed=True, color=FAT, width=0.6, fill=CREAM, layer=FILL)
    for p in ((2.3, 2.3), (4.0, 2.05), (3.3, 3.15)):
        coat(c, p, 0.36, 9, length=0.24, r=0.1, bend=0)
    eye, r = (9.35, 4.7), 2.1
    c.circle(eye, r, color=TAIL, width=0.9, fill="white", layer=FILL)
    half = 0.55
    w = (r ** 2 - half ** 2) ** 0.5
    c.path([(eye[0] - w, eye[1] - half), (eye[0] + w, eye[1] - half), (eye[0] + w, eye[1] + half), (eye[0] - w, eye[1] + half)], closed=True, color=None,
           fill=tint(WATER, 0.8), layer=FILL)
    for j in range(7):
        x = eye[0] - 1.35 + 0.45 * j
        for s in (1, -1):
            surfactant(c, (x, eye[1] + s * 0.42), 90 * s, length=0.72, r=0.14, bend=8 * (-1) ** j)
    c.text(eye, STRUT + "water")
    c.text((eye[0], eye[1] + 1.55), STRUT + "air")
    c.text((eye[0], eye[1] - 1.55), STRUT + "air")
    c.segment((5.7, 4.9), (eye[0] - r - 0.02, 4.75), color=TAIL, width=0.8)
    c.text((7.0, 1.75), STRUT + "the cleaning: down here", pos="right", gap=0)
    c.arrow((6.9, 1.75), (4.65, 1.95), color="muted", width=0.9)
    c.text((3.55, 6.1), STRUT + "foam: free soap is left")
