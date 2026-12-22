"""P2, Chapter 5, fig:far-part-undone. The pressure of the brown gas when the piston halves the room: up at once, and part of the way back."""

import math

from _p2_05 import K_SPLIT, NO2, alpha

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

A = alpha(K_SPLIT, 1)
P2, P4 = 2 * A / (1 + A), (1 - A) / (1 + A)            # NO2 and N2O4 at rest, 1 bar
JUMP = 2 * P2
TOTAL = 2 * P4 + P2                                    # as N2O4 only, after the push
END = (-K_SPLIT / 2 + math.sqrt(K_SPLIT ** 2 / 4 + 4 * K_SPLIT * TOTAL)) / 2
assert f"{P2:.3f} {JUMP:.3f} {END:.3f}" == "0.318 0.636 0.463", (P2, JUMP, END)
WHEN = 2.0


@figure("p2-05-part-undone", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="The pressure of the brown gas against the time. It rests at 0.318 bar, jumps to 0.636 bar when the piston goes down, and "
            "falls to 0.463 bar, where it stays. A dashed line shows that it does not come back to 0.318.")
def part_undone(c):
    pl.plot_frame(c, 0, 8, 0, 0.8, x="t", y="", xticks=(WHEN,), xticklabels=(r"\mathrm{push}",), yticks=(0, 0.2, 0.4, 0.6, 0.8))
    c.label((0, 0.8), r"p(\mathrm{NO_2}),\ \mathrm{bar}", pos="above right", gap=8)
    c.segment((WHEN, P2), (8, P2), color="muted", width=0.9, dash="dashed")
    curve = [(WHEN + 6 * k / 90, END + (JUMP - END) * math.exp(-1.2 * 6 * k / 90)) for k in range(91)]
    c.path([(0, P2), (WHEN, P2), *curve], color=NO2, width=1.6)
    c.text((0.9, P2), "0.318", pos="above", gap=4)
    c.text((WHEN, JUMP), "0.636", pos="above right", gap=3)
    c.text((7.2, END), "0.463", pos="above", gap=4)
    c.text((5.6, P2), "before the push", pos="below", gap=4, color="muted")
