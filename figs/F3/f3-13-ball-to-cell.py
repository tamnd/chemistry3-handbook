"""F3, Chapter 13, fig:con-ball-to-cell. From the ball to one cell in four steps, each 100 times larger."""

from _f3_13 import EDGE, FIXED, OTHER, READ, WIDE, tint

from chb.figlib import FULL, figure

FRAMES = ((200e6, "200 mm"), (2e6, "2 mm"), (20e3, r"20 µm"), (200, "200 nm"), (2, "2 nm"))     # width in nm
BASE = ((0, 0), (0.5, 0.5), (0.5, 0), (0, 0.5), (0.25, 0.25), (0.75, 0.75), (0.25, 0.75), (0.75, 0.25))
SIDE = 2.3                                # cm, one frame


@figure("f3-13-ball-to-cell", size=(FULL, 1.5), kind="drawing",
        alt="Five square pictures in a row, each 100 times larger than the one before. In 200 millimetres there is the whole ball. In 2 "
            "millimetres and in 20 micrometres there is only a straight edge. In 200 nanometres the edge has a thin skin. In 2 nanometres "
            "there are rows of atoms, and a square of 0.543 nanometres is marked, with eight atoms.")
def ball_to_cell(c):
    grey = tint("#475569", 0.6)
    for k, (wide, words) in enumerate(FRAMES):
        x0, s = 2.72 * k, SIDE / wide
        if k == 0:
            r = s * WIDE * 1e6 / 2
            c.circle((x0 + SIDE / 2, SIDE / 2), r, fill=grey, color=READ, width=0.8)
            q = (x0 + SIDE / 2, SIDE / 2 + r)
        elif k < 4:
            c.polygon([(x0, 0), (x0 + SIDE, 0), (x0 + SIDE, SIDE / 2), (x0, SIDE / 2)], fill=grey, color="none", width=0)
            c.segment((x0, SIDE / 2), (x0 + SIDE, SIDE / 2), color=OTHER if k == 3 else READ, width=1.6 if k == 3 else 0.8)
            q = (x0 + SIDE / 2, SIDE / 2 - (0.12 if k == 3 else 0))
        else:
            a = s * EDGE / 1000
            c.polygon([(x0, 0), (x0 + SIDE, 0), (x0 + SIDE, SIDE), (x0, SIDE)], fill=tint("#475569", 0.88), color="none", width=0)
            n = int(SIDE / a) + 1
            c.polygon([(x0 + 0.2 + a * p, 0.2 + a * q) for p, q in ((1, 1), (2, 1), (2, 2), (1, 2))], fill=tint(FIXED, 0.8), color=FIXED, width=0.9)
            for i in range(n + 1):
                for j in range(n + 1):
                    for u, v in BASE:
                        x, y = 0.2 + a * (i + u) + 0.07, 0.2 + a * (j + v) + 0.07
                        if x < SIDE - 0.06 and y < SIDE - 0.06:
                            c.point((x0 + x, y), color=FIXED if (i, j) == (1, 1) else READ, r=1.4)
            q = None
        c.polygon([(x0, 0), (x0 + SIDE, 0), (x0 + SIDE, SIDE), (x0, SIDE)], width=0.7)
        c.text((x0 + SIDE / 2, -0.35), words, pos="center")
        if q:
            b = 0.09
            c.polygon([(q[0] - b, q[1] - b), (q[0] + b, q[1] - b), (q[0] + b, q[1] + b), (q[0] - b, q[1] + b)], color="ink", width=0.7)
            c.path([(q[0] + b, q[1] + b), (x0 + 2.72, SIDE)], color="muted", width=0.5)
            c.path([(q[0] + b, q[1] - b), (x0 + 2.72, 0)], color="muted", width=0.5)
