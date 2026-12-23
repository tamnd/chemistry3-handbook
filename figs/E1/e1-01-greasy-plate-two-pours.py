"""E1, Chapter 1, fig:soa-opening. The same plate with a cold film of fat, under the tap, without soap and with one drop of it."""

from _e1 import page, solid
from _e1_01 import CREAM, FAT, STRUT, WATER, bead, ellipse, foam, stream, tap, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("e1-01-greasy-plate-two-pours", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures of one plate with a pale film of fat under a running tap. Left: the water stands on the fat in round drops, and drops fall "
            "from the rim. Right: after one drop of dish soap the water lies on the plate as a flat sheet with a few bubbles. Below each, a cut "
            "through the plate: round drops on the film at the left, one flat layer of water at the right.")
def greasy_plate(c):
    page(c, FULL, 3.0)
    for x, soap in ((3.3, False), (10.15, True)):
        c.text((x, 7.25), STRUT + ("one drop of dish soap" if soap else "water only"))
        c.path(ellipse((x, 3.95), 2.9, 1.15), closed=True, color="ink", width=1.0, fill="#F7F8FA")
        c.path(ellipse((x, 4.02), 2.25, 0.82), closed=True, color="muted", width=0.6, fill="white")
        c.path(ellipse((x, 4.02), 2.15, 0.76), closed=True, color=None, fill=tint(WATER, 0.62) if soap else CREAM)
        tap(c, (x, 5.75), 0.8)
        stream(c, x, 5.75, 4.05, 0.1)
        if soap:
            c.path(ellipse((x, 4.02), 1.5, 0.5, a0=20, a1=160), color="white", width=0.9)
            foam(c, x - 1.7, x - 0.75, 3.7, 3.95, 0.11, 1)
            foam(c, x + 0.8, x + 1.55, 3.62, 3.85, 0.11, 2)
            c.path(ellipse((x + 2.75, 3.3), 0.13, 0.45), closed=True, color=None, fill=tint(WATER, 0.55))
        else:
            for dx, dy, r in ((-1.55, 0.1, 0.2), (-1.05, -0.32, 0.25), (-0.95, 0.28, 0.14), (-0.42, -0.02, 0.24), (0.38, -0.38, 0.22), (0.5, 0.1, 0.2), (1.05, 0.25, 0.15),
                              (1.12, -0.18, 0.24), (1.68, 0.02, 0.18), (-0.35, -0.5, 0.13)):
                bead(c, (x + dx, 4.02 + dy), r, 0.8)
            for dx, dy, r in ((2.86, 3.35, 0.15), (2.95, 2.75, 0.12)):
                bead(c, (x + dx, dy), r)
        solid(c, x - 2.6, 0.75, x + 2.6, 1.15)
        c.path([(x - 2.6, 1.15), (x + 2.6, 1.15), (x + 2.6, 1.32), (x - 2.6, 1.32)], closed=True, color=FAT, width=0.6, fill=CREAM)
        if soap:
            c.path([(x - 2.6, 1.32), (x + 2.6, 1.32), (x + 2.6, 1.62), (x - 2.6, 1.62)], closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.7))
        else:
            for dx, r in ((-1.9, 0.3), (-0.7, 0.36), (0.55, 0.27), (1.8, 0.34)):
                bead(c, (x + dx, 1.32 + 0.86 * r), r, 0.9)
        c.text((x, 0.3), STRUT + "a cut through the plate, the fat and the water", color="mutedtext")
