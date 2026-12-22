"""P2, Chapter 6, fig:fas-two-clock-models. Half the peroxide: one model keeps the time, the other doubles it."""

import json
import math
import os

from _p2_06 import IODINE, ROOT

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

NEW = "#7B2D8B"
with open(os.path.join(ROOT, "sims", "P2", "vitamin-c-clock", "out", "summary.json"), encoding="utf-8") as f:
    S = json.load(f)
C0, B0, M0, P0 = S["c0_mM"], S["b0_mM"], S["m0_mM"], S["p0_mM"]
LEVEL = S["law_2019"]["formula_s"]
K2 = math.log(P0 / (P0 + B0 - C0)) / (S["law_2025"]["formula_s"] * M0)               # L/(mmol s) at 22 °C


def falling(p):
    """The switch in the model of 2025, order one in peroxide and in iodide: ln(p0/(p0 + b0 - c0)) = k2 m0 t."""
    return math.log(p / (p + B0 - C0)) / (K2 * M0)


assert abs(K2 * 1000 / (0.0663 * math.exp(-56 / 8.31446e-3 * (1 / 295.15 - 1 / 313.15))) - 1) < 0.005
assert round(LEVEL, -1) == 480 and round(falling(P0)) == 149 and round(falling(P0 / 2), -1) == 300


@figure("p2-06-two-clock-models", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph, computed. Time of the switch against the peroxide. In the model of 2019 the line is level at 480 "
            "seconds. In the model of 2025 the curve falls: 300 seconds with 88 millimoles per litre and 150 seconds "
            "with 176.")
def two_clock_models(c):
    pl.plot_frame(c, 0, 220, 0, 600, x="p_0", y=r"t_\mathrm{s}", xunit="mmol/L", yunit="s", xticks=(0, 50, 100, 150, 200),
                  yticks=(0, 100, 200, 300, 400, 500, 600))
    c.curve([(45, LEVEL), (215, LEVEL)], color=IODINE, width=1.6)
    c.curve([(p, falling(p)) for p in range(45, 216, 5)], color=NEW, width=1.6)
    for p in (P0 / 2, P0):
        c.path([(p, 0), (p, LEVEL)], color="muted", width=0.6, dash="dashed")
        c.point((p, LEVEL), color=IODINE, r=2.5)
        c.point((p, falling(p)), color=NEW, r=2.5)
        c.text((p, falling(p)), f"{falling(p):.0f} s" if p == P0 else "300 s", pos="above right", color=NEW, gap=2)
    c.text((132, LEVEL), "model of 2019: 480 s", pos="above", color=IODINE, gap=4)
    c.text((118, 262), "model of 2025", pos="right", color=NEW, gap=0)
    c.arrow((P0 - 4, 45), (P0 / 2 + 4, 45), width=0.8)
    c.text((132, 45), "half the peroxide", pos="above", gap=2.5)
