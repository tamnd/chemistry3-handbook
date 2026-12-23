"""P3, Chapter 3, fig:tab-small. Two large heats and the small one between them, and the end of a bar forty times larger."""

from _p3_03 import HEAT, STOCK, STRUT, WORK, grey, page, tint

from chb.figlib import FULL, figure

W = 0.95 * FULL
WATER_, FIRE_ = 1.5 * 285.83, 382.8
NH3 = WATER_ - FIRE_
K, X0 = 8.6 / 430, 3.3                                   # cm for one kJ


@figure("p3-03-small-difference-of-large", size=(W, 2.7), aspect="auto", kind="graph",
        alt="Bars for 428.7 kJ, the water, and 382.8 kJ, the measured heat, and a short one of 45.9 kJ, the difference. Below, the end of the second bar is forty "
            "times larger, and an error of 0.1 percent is a band of 0.77 kJ from 382.4 to 383.2.")
def small(c):
    page(c, W, 2.7)
    assert abs(NH3 - 45.9) < 0.06
    for y, name, a, b, col in ((6.0, r"$1.5\ \mathrm{H_2O}$ forms", 0, WATER_, STOCK), (5.05, "ammonia burns", 0, FIRE_, HEAT), (4.1, "the difference", FIRE_, WATER_, WORK)):
        c.text((X0 - 0.2, y), STRUT + name, pos="left", gap=0)
        c.path([(X0 + K * a, y - 0.28), (X0 + K * b, y - 0.28), (X0 + K * b, y + 0.28), (X0 + K * a, y + 0.28)], closed=True, fill=tint(col, 0.6), color=col, width=0.9)
        c.text((X0 + K * a + (0.15 if a == 0 else -0.15), y), STRUT + f"${b - a:.1f}$ kJ", color="ink", pos="right" if a == 0 else "left", gap=0)
    big = 40 * K
    y0, y1, lo = 1.0, 1.85, 378.0
    x = lambda v: X0 + big * (v - lo)
    hi = lo + 8.6 / big
    c.path([(x(lo), y0), (x(FIRE_), y0), (x(FIRE_), y1), (x(lo), y1)], closed=True, fill=tint(HEAT, 0.6), color=None)
    e = 0.001 * FIRE_
    c.path([(x(FIRE_ - e), y0 - 0.12), (x(FIRE_ + e), y0 - 0.12), (x(FIRE_ + e), y1 + 0.12), (x(FIRE_ - e), y1 + 0.12)], closed=True, fill=tint(HEAT, 0.25), color=None)
    c.segment((x(FIRE_), y0 - 0.12), (x(FIRE_), y1 + 0.12), color="ink", width=1.2)
    c.segment((x(lo), y0 - 0.12), (x(hi), y0 - 0.12), color="ink", width=0.8)
    for v in range(int(lo), int(hi) + 1, 2):
        c.segment((x(v), y0 - 0.12), (x(v), y0 - 0.26), color="ink", width=0.8)
        c.text((x(v), y0 - 0.5), STRUT + f"${v}$", gap=0, size="footnotesize")
    c.text((x(FIRE_ + e) + 0.2, 1.43), STRUT + r"an error of 0.1 \%", color=HEAT, pos="right", gap=0)
    c.text((X0 - 0.2, 1.43), STRUT + "forty times larger", color="mutedtext", pos="left", gap=0)
    for q in (lo, hi):
        c.segment((X0 + K * q, 4.77), (x(q), 1.98), color="muted", width=0.6, dash="dotted")
    grey(c, X0 + 8.7, 0.12, "")
