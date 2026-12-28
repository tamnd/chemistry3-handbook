"""P8, Chapter 10, fig:stl-from-time. From a time to a size in three steps."""

import random

from _p8_10 import ORANGE, RED, T, arrow, page, words

from chb.figlib import figure


@figure("p8-10-from-time-to-size", size=(5.3, 2.7), kind="story",
     alt="Four boxes in a row with arrows between them: a trembling line of brightness, a time, a diffusion coefficient, a diameter. Under the first arrow stands: each ray is turned aside only once. Under the second: angle, colour and index are known. Under the third: a ball by itself, and the viscosity is known.")
def from_time_to_size(c):
    page(c, 5.3, 2.7)
    rng = random.Random(10)
    X = (0.3, 3.75, 7.2, 10.65)
    for x, t in zip(X, ("light", "time", "dance", "size")):
        c.rounded_rect(x, 2.9, x + 2.5, 5.2, 0.12, fill="white", color="ink", width=1.0)
        words(c, x + 1.25, 5.65, t)
    v, pts = 0.0, []
    for k in range(56):
        v = 0.75 * v + rng.gauss(0, 0.32)
        pts.append((X[0] + 0.2 + 2.1 * k / 55, 4.05 + max(-0.95, min(0.95, v))))
    c.path(pts, color=RED, width=1.2)
    c.text((X[1] + 1.25, 4.05), "$\\tau_\\mathrm{c}$", pos="center", gap=0)
    c.text((X[2] + 1.25, 4.05), "$D = \\frac{1}{q^2\\tau_\\mathrm{c}}$", pos="center", gap=0)
    c.text((X[3] + 1.25, 4.05), "$d = \\frac{k_\\mathrm{B}T}{3\\pi\\eta\\,D}$", pos="center", gap=0)
    for k, n in enumerate((["each ray is", "turned aside", "only once"], ["the angle, the", "colour and the", "index are known"], ["a ball by itself,", "and the viscosity", "is known"])):
        x = X[k] + 2.97
        arrow(c, (X[k] + 2.6, 4.05), (X[k + 1] - 0.1, 4.05), ORANGE, 2.0)
        c.segment((x, 3.8), (x, 2.45), color=ORANGE, width=0.8, dash="dashed")
        words(c, x, 1.7, n)
    words(c, 6.7, 0.45, "The step holds only if what stands below it holds.")
