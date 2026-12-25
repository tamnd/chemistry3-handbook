"""A3, Chapter 8, fig:ppr-share. Ten molecules of each colour at one moment, and the places on the strip."""

from _a3_08 import FIRST, SECOND, WATER, field, page, strip, tint, words

from chb.figlib import FULL, figure

H = 3.3


@figure("a3-08-share-of-time", size=(FULL, H), kind="particles",
        alt="Left: two gaps between fibres. In the upper one eight of ten ochre molecules are in the moving water and two sit on the fibres. In the lower one four "
            "of ten blue molecules are in the water and six sit. Right: a strip with the front at 1, the ochre spot at 0.8 and the blue spot at 0.4 of the way.")
def share(c):
    page(c, FULL, H)
    for y, ink, up, a, b in ((5.75, SECOND, (0, 1, 3, 4, 5, 6, 8, 9), "8 float, 2 are held", "share 0.8"), (2.2, FIRST, (1, 4, 6, 9), "4 float, 6 are held", "share 0.4")):
        field(c, 0.3, y - 1.05, 9.0, y + 1.05, tint(WATER, 0.88))
        for z in (y - 1.17, y + 1.17):
            c.rounded_rect(0.3, z - 0.13, 9.0, z + 0.13, 0.1, color="#8B7355", width=0.8, fill=tint("#8B7355", 0.65))
        for k in range(10):
            x = 0.85 + 0.85 * k
            z = y + (0.42, -0.2, 0.15, -0.45, 0.5)[k % 5] if k in up else y + (0.88 if k % 2 else -0.88)
            c.circle((x, z), 0.17, fill=ink if ink == FIRST else tint(ink, 0.7), color=ink, width=1.3)
            if k in up:
                c.arrow((x + 0.17, z), (x + 0.6, z), color=WATER, width=1.2)
        words(c, 0.3, y - 1.65, a, ink, "right")
        words(c, 9.0, y - 1.65, b, ink, "left")
    at = strip(c, 11.0, 1.4, 1.3, 0.1, front=60, spots=((24, FIRST), (48, SECOND)), low=-10, high=67)
    for mm, t in ((0, "0"), (24, "0.4"), (48, "0.8"), (60, "1")):
        words(c, 11.85, at(mm), t, pos="right")
    c.arrow((9.1, 5.75), (10.3, at(48)), color=SECOND, width=1.0, dash="dashed")
    c.arrow((9.1, 2.6), (10.3, at(24)), color=FIRST, width=1.0, dash="dashed")
