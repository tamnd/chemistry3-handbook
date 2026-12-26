"""T2, Chapter 5, fig:cnv-where-the-analogy-fails. A plate along the wind and a ball with a wake."""

from _t2 import GREY, MOMENTUM, RIGHT, WATER, WRONG, flux, hatch, words
from _t2_05 import BACK, eddy, math, page, rect, stream, tint

from chb.figlib import FULL, figure


@figure("t2-05-where-the-analogy-fails", size=(FULL, 2.9), kind="drawing",
        alt="On the left a flat plate along the wind with small arrows of friction on both sides. On the right a ball with stream lines "
            "that leave it at its sides, and wild curls behind it. A thick arrow pulls the ball back.")
def views(c):
    page(c, FULL, 2.9)
    y = 3.75
    rect(c, 0.3, 1.7, 5.9, 5.8, colour=None, fill=WATER, k=0.93, width=0, layer=BACK)
    rect(c, 6.6, 1.7, 13.2, 5.8, colour=None, fill=WATER, k=0.93, width=0, layer=BACK)
    hatch(c, 1.6, y - 0.1, 5.2, y + 0.1)
    for s in (1, -1):
        for h in (0.75, 1.3, 1.8):
            stream(c, (0.5, y + s * h), (5.6, y + s * h), width=1.0)
        for x in (1.75, 2.65, 3.55, 4.45):
            flux(c, (x, y + s * 0.32), (x + 0.6, y + s * 0.32), "momentum", width=1.6)
    words(c, 3.1, 6.55, "a plate along the wind")
    words(c, 3.1, 1.15, ["all the drag is friction"], colour=RIGHT)
    words(c, 3.1, 0.55, "friction tells the heat", colour=RIGHT)
    # the ball
    x, r = 8.7, 0.8
    c.circle((x, y), r, color="ink", width=1.3, fill=tint(GREY, 0.75))
    for s in (1, -1):
        for h in (0.08, 0.5, 1.0):
            pts = []
            for k in range(61):
                a = -2.0 + 4.6 * k / 60
                bump = r * 1.12 * math.exp(-((max(0, abs(a) - 0.1) / 1.0) ** 2)) if a < 0 else r * 1.12
                pts.append((x + a, y + s * (h + bump * (1 - 0.45 * h))))
            pts = [p for p in pts if (p[0] - x) ** 2 + (p[1] - y) ** 2 > (r + 0.05) ** 2]
            c.path(pts, color=WATER, width=1.0, arrow="->")
    for a, b, q, t in ((1.35, 0.42, 0.34, 1), (1.35, -0.42, 0.34, -1), (2.3, 0.2, 0.42, 1), (2.6, -0.5, 0.3, -1), (3.4, 0.38, 0.36, -1), (3.5, -0.4, 0.33, 1)):
        eddy(c, x + a, y + b, q, turn=t, start=a, width=0.9, colour=MOMENTUM)
    c.arrow((x - 0.35, y), (x + 0.75, y), color=WRONG, width=2.6)
    words(c, 9.9, 6.55, "a ball in the wind")
    words(c, 9.9, 1.15, "most of the drag is a pull of the wake", colour=WRONG)
    words(c, 9.9, 0.55, "the drag does not tell the heat", colour=WRONG)
