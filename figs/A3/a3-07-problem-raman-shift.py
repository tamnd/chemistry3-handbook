"""A3, Chapter 7, fig:ift-problem-shift. Light of 532 nanometres goes in, and two lines stand beside it."""

import numpy as np
from _a3_07 import GREEN, ONE, foothold, frame, model, page, say, under
from chb.figlib import FULL, figure


@figure("a3-07-problem-raman-shift", size=(FULL, 2.4), aspect="auto", kind="spectrum",
        alt="A spectrum with an axis in nanometres. A tall green line at 532, a small line at 561.6 and a very small one at 505.3.")
def problem_raman_shift(c):
    page(c, FULL, 2.4)
    model(c, 13.3, 5.75, "model of the heights")
    g = frame(c, (495, 575), (0, 1), (0.6, 1.4, 13.0, 5.4))
    for at, tall, hue in ((532, 1.0, GREEN), (561.6, 0.36, "#A16207"), (505.3, 0.07, ONE)):
        under(c, g, lambda v, a=at, h=tall: h * np.exp(-(((v - a) / 0.35) ** 2)), hue, 0.6, n=120, lo=at - 1.6, hi=at + 1.6, width=1.8)
        say(c, g(at, 0)[0] + (0.25 if tall == 1 else 0), g(0, tall)[1] - 0.3 if tall == 1 else g(0, tall)[1] + 0.35, f"{at:g}", pos="right" if tall == 1 else "center", hue=hue)
    c.segment((g(532, 0)[0] - 0.25, 4.95), (g(532, 0)[0] + 0.2, 5.15), color="ink", width=1.0)
    c.segment((g(532, 0)[0] - 0.25, 4.8), (g(532, 0)[0] + 0.2, 5.0), color="ink", width=1.0)
    foothold(c, g, (500, 510, 520, 530, 540, 550, 560, 570), drop=0.32)
    say(c, 6.8, 0.5, "wavelength in nanometres; the tall line is cut off", small=True, hue="muted")
