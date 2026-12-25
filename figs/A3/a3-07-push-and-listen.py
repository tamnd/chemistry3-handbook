"""A3, Chapter 7, fig:ift-push. A tube in a magnet, a coil, a push and a sound that fades."""

import numpy as np
from _a3_07 import ANALYTE, METAL, WRONG, curve, frame, line, page, say, tint
from chb.figlib import FULL, figure


@figure("a3-07-push-and-listen", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Left, a thin tube hangs inside a coil, between the two poles of a large magnet. The field goes across the tube, from pole to pole. Right, three steps from left to right: a short push from the coil, silence of the coil, and a wave in the coil that fades away.")
def push_and_listen(c):
    page(c, FULL, 2.8)
    for x0, x1 in ((0.4, 1.75), (3.45, 4.8)):
        c.rounded_rect(x0, 1.3, x1, 6.0, 0.15, color=METAL, width=1.3, fill=tint(METAL, 0.75))
    for y in (2.1, 5.5):
        c.arrow((1.85, y), (3.35, y), color=METAL, width=1.4)
    say(c, 1.08, 3.65, "N", hue=METAL)
    say(c, 4.12, 3.65, "S", hue=METAL)
    c.polygon([(2.42, 2.6), (2.78, 2.6), (2.78, 6.7), (2.42, 6.7)], fill="white", color="ink", width=1.0)
    c.polygon([(2.45, 2.63), (2.75, 2.63), (2.75, 4.4), (2.45, 4.4)], fill=tint(ANALYTE, 0.6), color=None, width=0)
    for k in range(5):
        y = 2.95 + 0.32 * k
        c.segment((2.2, y), (3.0, y + 0.1), color="#B45309", width=1.8)
    say(c, 2.6, 0.85, "a strong magnet, always on")
    say(c, 5.0, 6.45, "tube with the sample", small=True, pos="right")
    c.segment((4.95, 6.45), (2.85, 6.45), color="muted", width=0.8)
    say(c, 5.0, 3.5, "coil", small=True, pos="right", hue="#B45309")
    c.segment((4.95, 3.5), (3.05, 3.5), color="#B45309", width=0.8)
    g = frame(c, (0, 10), (-1, 1), (7.3, 2.3, 13.2, 5.2))
    line(c, g, 0, 0, 10, 0, hue="muted")
    curve(c, g, lambda t: np.where((t > 0.3) & (t < 1.5), 0.95 * np.cos(2 * np.pi * 4 * t), 0), WRONG, 1.2, n=1000, lo=0.2, hi=1.6)
    curve(c, g, lambda t: 0.75 * np.exp(-(t - 2.6) / 2.4) * np.cos(2 * np.pi * 1.7 * (t - 2.6)), ANALYTE, 1.4, n=800, lo=2.6)
    say(c, g(0.9, 0)[0], 5.7, "push", hue=WRONG)
    say(c, g(5.6, 0)[0], 5.7, "listen", hue=ANALYTE)
    c.arrow((7.3, 1.7), (13.2, 1.7), color="ink", width=1.0)
    say(c, 10.25, 1.25, "time", small=True, hue="muted")
