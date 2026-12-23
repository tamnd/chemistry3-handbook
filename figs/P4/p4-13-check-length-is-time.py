"""P4, Chapter 13, fig:jum-check-length-is-time. A stream with 5.0 m/s and a mark at 4 cm."""

from _p4_13 import HIDDEN, WIDE, fade, math, page, tint, tube, way

from chb.figlib import figure

assert round(0.040 / 5.0 * 1000, 6) == 8


@figure("p4-13-check-length-is-time", size=(WIDE, 1.45), kind="apparatus",
        alt="A mixer at the left and a tube that runs to the right with marks for each centimetre from 0 to 5. The colour fades along the tube. An arrow points at the mark of 4 "
            "centimetres and has a question mark. The speed is written as 5.0 metres per second.")
def check(c):
    page(c, WIDE, 1.45)
    y, r, x0 = 1.75, 0.34, 1.5
    x = lambda d: x0 + 1.55 * d
    fade(c, x0, x(5.35), y, r, HIDDEN, lambda u: math.exp(-2 * u))
    tube(c, x0, x(5.35), y, r)
    c.circle((1.15, y), 0.48, n=60, width=1.2, fill=tint(HIDDEN, 0.3))
    way(c, (x(5.2), y), (10.6, y), width=1.4)
    for d in range(6):
        c.segment((x(d), y - r), (x(d), y - r - 0.22), width=1.0)
        c.text((x(d), y - r - 0.52), f"{d}", pos="center")
    c.text((x(0.5), y - r - 1.05), "length in cm", pos="center")
    way(c, (x(4), y + 1.25), (x(4), y + r + 0.08), width=1.6)
    c.text((x(4), y + 1.55), "how old?", pos="center")
    c.text((x(1.4), y + 0.85), "5.0 m/s", pos="center")
