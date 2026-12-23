"""O1, Chapter 5, fig:trn-cold-signal. The signals of the methyl group in the warm and in the cold, drawn after the ratio 164 to 1."""

import numpy as np
from _o1_05r import COLD, DEAR, OUTWARD, page, ph, words

from chb.figlib import FULL, figure

H = 2.35
RATIO, BIG = 164, 50


def line(x, at, w):
    """A line of area 1 of the shape of Lorentz, at `at`, with the half width w."""
    return w / np.pi / ((x - at) ** 2 + w ** 2)


@figure("o1-05-cold-signal", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two drawings of signals. In the warm there is one signal. In the cold there is one tall signal of area 164 and, to its right, a signal of area 1 that "
            "you see only in a part that is drawn fifty times higher.")
def cold_signal(c):
    page(c, FULL, H)
    x = np.linspace(0, 10, 801)
    warm = line(x, 3.95, 0.08)
    cold = (RATIO * line(x, 3.6, 0.08) + line(x, 7.6, 0.08)) / (RATIO + 1)
    top = warm.max() * 1.05
    for x0, y, name in ((0.5, warm, "warm: flips are fast"), (7.3, cold, "cold, 172 K: flips are slow")):
        f = ph.Frame(c, (0, 10), (0, top), box=(x0, 1.2, x0 + 5.7, 5.0))
        c.segment(f(0, 0), f(10, 0), color="ink", width=0.9)
        f.curve((x, y), color=COLD)
        words(c, x0 + 2.85, 0.45, name)
        if y is cold:
            part = x > 6.4
            f.curve((x[part], BIG * line(x[part], 7.6, 0.08) / (RATIO + 1) + 0.25), color=DEAR)
            c.text(f(7.9, BIG * line(7.6, 7.6, 0.08) / (RATIO + 1) + 0.25) + (0.0, 0.3), rf"$\times {BIG}$", color=DEAR)
            c.text(f(7.6, 0) + (0, -0.27), "upright: 1", color=DEAR)
            c.text(f(3.6, 0) + (0, -0.27), f"outward: {RATIO}", color=OUTWARD)
