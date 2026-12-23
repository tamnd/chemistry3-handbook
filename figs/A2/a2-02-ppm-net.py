"""A2, Chapter 2, fig:mas-net. Nets of 5, 20 and 100 ppm round 166.0623 over all formulas of C, H, N and O."""

from _a2_02 import FULL, GREY, MASS, OUT, STRUT, figure, formulas, page, tex

AT = 166.0623
LINES = formulas(166)


@figure("a2-02-ppm-net", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Three rows over the same axis from 166.04 to 166.085. Each row has short lines for the formulas and a shaded net round the "
            "measured mass 166.0623. The net of 5 ppm holds one formula, C9H10O3. The net of 20 ppm holds three. The net of 100 ppm "
            "holds thirteen. Lines outside a net are grey.")
def net(c):
    page(c, FULL, 3.5)
    x0, x1, lo, hi = 2.9, 13.1, 166.04, 166.085
    at = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    c.text((at(AT), 8.6), STRUT + "measured: 166.0623", color=MASS)
    c.segment((at(AT), 1.25), (at(AT), 8.3), color=MASS, width=0.8, dash="dotted")
    for k, ppm in enumerate((5, 20, 100)):
        y = 6.35 - 2.45 * k
        d = AT * ppm * 1e-6
        c.polygon([(at(AT - d), y), (at(AT + d), y), (at(AT + d), y + 1.7), (at(AT - d), y + 1.7)], color=GREY, width=0.8, fill="#E7ECEF")
        c.segment((x0, y), (x1, y), color="ink", width=0.7)
        inside = 0
        for m, _ in LINES:
            if lo < m < hi:
                on = abs(m - AT) <= d
                inside += on
                c.segment((at(m), y), (at(m), y + (1.15 if on else 0.6)), color="ink" if on else OUT, width=1.7 if on else 0.8)
        c.text((0.15, y + 1.1), STRUT + f"{ppm} ppm", pos="right", gap=0)
        c.text((0.15, y + 0.55), STRUT + f"{inside} formula" + "s" * (inside > 1), pos="right", gap=0, color="mutedtext")
        if k == 0:
            c.text((at(AT) + 0.3, y + 1.3), STRUT + tex("C9H10O3"), pos="right", gap=0)
    for j in range(5):
        v = 166.04 + 0.01 * j
        c.tick((at(v), 1.45), (0, 1), length=5)
        c.text((at(v), 1.05), STRUT + f"{v:.2f}", color="mutedtext")
    c.text(((x0 + x1) / 2, 0.4), STRUT + "mass of the ion in u")
