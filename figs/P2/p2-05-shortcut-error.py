"""P2, Chapter 5, fig:far-shortcut-error. The split part of N2O4 at 25 °C, exact and with the shortcut."""

import math

from _p2_05 import BACKWARD, K_SPLIT, alpha

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


def short(p):
    return math.sqrt(K_SPLIT / (4 * p))


assert [f"{short(p):.3f}" for p in (1, 0.1)] == ["0.192", "0.608"] and [f"{alpha(K_SPLIT, p):.3f}" for p in (1, 0.1)] == ["0.189", "0.520"]
assert f"{short(0.037):.2f}" == "1.00"


@figure("p2-05-shortcut-error", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The split part against the pressure from 0.01 to 10 bar on a log scale. From 1 bar to 10 bar the exact curve and the "
            "shortcut lie on each other. At 0.1 bar the shortcut gives 0.61 and the exact curve 0.52. At 0.037 bar the shortcut "
            "reaches 1, where all is split, and goes on above it. The exact curve stays below 1.")
def shortcut_error(c):
    pl.plot_frame(c, -2, 1, 0, 1.4, x="p", y="", xunit="bar", xticks=(), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4))
    for e, w in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")):
        c.tick((e, 0), (0, 1), 4)
        c.text((e, 0), w, pos="below", gap=5)
    c.segment((-2, 1), (1, 1), color="ink", width=0.9, dash="dashed")
    c.text((1, 1), "all is split", pos="above left", gap=3)
    low = math.log10(K_SPLIT / 4 / 1.4 ** 2)
    c.curve([(low + (1 - low) * i / 120, short(10 ** (low + (1 - low) * i / 120))) for i in range(121)], color=BACKWARD, dash="dashed")
    c.curve([(-2 + 3 * i / 120, alpha(K_SPLIT, 10 ** (-2 + 3 * i / 120))) for i in range(121)], color="accent")
    for f, col, pos in ((short, BACKWARD, "above right"), (lambda p: alpha(K_SPLIT, p), "accent", "below left")):
        c.point((-1, f(0.1)), r=2.6, color=col)
        c.text((-1, f(0.1)), f"{f(0.1):.2f}", pos=pos, gap=3, color=col)
    c.text((-1.42, 1.2), "shortcut", pos="right", gap=0, color=BACKWARD)
    c.text((-1.95, 0.72), "exact", pos="right", gap=0, color="accent")
    c.text((-2, 1.4), "part split", pos="above", gap=14)
