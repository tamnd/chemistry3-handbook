"""P4, Chapter 1, fig:rat-volume-that-grows. The same 20 dots of salt in more and more water, and the concentration."""

import random

from _p4_01 import FULL, USED, WATER, frame, page, tint

from chb.figlib import FILL, figure

TIMES = (0, 1, 5, 10)                                  # min; 10 mL of water run in each minute
SALT = 20


def conc(t):
    return 0.100 * 100 / (100 + 10 * t)                # mol/L


assert [round(conc(t), 3) for t in TIMES] == [0.100, 0.091, 0.067, 0.050]


@figure("p4-01-volume-that-grows", size=(FULL, 2.0), kind="drawing",
        alt="Four glasses with the same 20 dots of salt, at 0, 1, 5 and 10 minutes. The water stands higher each time, at 100, "
            "110, 150 and 200 millilitres. Right, a curve of the concentration, which falls from 0.100 to 0.050 moles per litre "
            "in ten minutes and gets flatter.")
def more_water(c):
    page(c, FULL, 2.0)
    for i, t in enumerate(TIMES):
        x0, w, y0 = 0.25 + 1.95 * i, 1.5, 1.35
        volume = 100 + 10 * t
        h = 2.9 * volume / 200
        c.path([(x0, y0 + h), (x0, y0), (x0 + w, y0), (x0 + w, y0 + h)], closed=True, color=None, fill=tint(WATER, 0.82), layer=FILL)
        c.segment((x0, y0 + h), (x0 + w, y0 + h), color=WATER, width=0.7)
        c.path([(x0, y0 + 3.3), (x0, y0), (x0 + w, y0), (x0 + w, y0 + 3.3)], width=1.0)
        rnd, at = random.Random(11), []
        while len(at) < SALT:
            p = (rnd.uniform(0.12, w - 0.12), rnd.uniform(0.04, 0.96))
            if all((p[0] - q[0]) ** 2 + ((p[1] - q[1]) * h) ** 2 > 0.2 ** 2 for q in at):
                at.append(p)
        for u, v in at:
            c.circle((x0 + u, y0 + v * h), 0.055, n=20, color=USED, fill=USED, width=0.3)
        c.text((x0 + w / 2, 0.95), f"{t} min", pos="center")
        c.text((x0 + w / 2, 0.45), f"{volume} mL", pos="center", color=WATER)
    f = frame(c, (0, 10), (0, 0.1), (9.15, 0.95, 12.2, 4.1))
    f.axes("t", "c", "min", "mol/L", xticks=(0, 5, 10), yticks=(0, 0.05, 0.1), yticklabels=["0", "0.05", "0.10"], over=0.28)
    f.curve(conc, 0, 10, color=USED)
    for t in TIMES:
        c.point(f(t, conc(t)), color=USED, r=1.8)
