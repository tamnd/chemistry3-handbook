"""M1, Chapter 7: growth to the level."""

import math

from _m1_07 import LIVES, NAMES, graph, page, words

from chb.figlib import FULL, figure


H = 2.3


@figure("m1-07-growth-to-the-level", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three curves climb from zero to the final level. Styrene is there after about one tenth of a second, methyl methacrylate after two tenths, and "
            "dodecyl methacrylate needs almost half a second.")
def to_the_level(c):
    page(c, FULL, H)
    f = graph(c, (0, 0.5), (0, 1.05), (1.3, 1.15, 9.0, 5.1), (0, 0.1, 0.2, 0.3, 0.4, 0.5), (0, 0.5, 1), "time in seconds", "living chains, as a share of the final level")
    for (name, (_, tau, _, _)), y in zip(LIVES.items(), (1.0, 0.93, 0.86), strict=True):
        words_, ink, dash = NAMES[name]
        f.curve(lambda t, tau=tau: math.tanh(t / tau), 0, 0.5, color=ink, width=1.8, dash=dash, n=160)
    for k, name in enumerate(LIVES):
        t, ink, dash = NAMES[name]
        y = 4.3 - 0.95 * k
        c.segment((9.3, y), (10.0, y), color=ink, width=1.8, dash=dash)
        words(c, 10.15, y, t, pos="right")
        words(c, 10.15, y - 0.4, f"life {LIVES[name][1]:.{3 if LIVES[name][1] < 0.1 else 2}f} s", "mutedtext", "right")
