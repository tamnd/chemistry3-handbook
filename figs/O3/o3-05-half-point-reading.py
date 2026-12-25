"""O3, Chapter 5, fig:hid-half-point-reading. Four steps from the ceiling to the half point."""

from _o3 import IN, STRUT
from _o3_05 import TOP, bend, dots, graph, model, page

from chb.figlib import FULL, figure


@figure("o3-05-half-point-reading", size=(FULL, 2.35), kind="graph",
        alt="The bent curve with four numbered steps: up to the ceiling, down to half of it, across to the curve, and down to 0.050 mol per litre on the axis.")
def views(c):
    page(c, FULL, 2.35)
    f = graph(c, (1.4, 1.35, 8.9, 4.9), (0, 0.30), (0, 2.4), r"$[\mathrm{B}]$, mol/L", r"$k_\mathrm{obs}$, $\mathrm{s^{-1}}$",
              (0, 0.05, 0.10, 0.20, 0.30), (0, 1.0, 2.0), ["0", "0.05", "0.10", "0.20", "0.30"], ["0", "1.0", "2.0"], grid=False)
    f.curve(bend, 0, 0.30, color="ink", width=1.6)
    bs = (0.01, 0.02, 0.05, 0.10, 0.17, 0.25)
    dots(c, f, bs, [bend(b) for b in bs])
    f.curve(([0, 0.30], [TOP, TOP]), color=IN, width=1.0, dash="dashed")
    p = f(0.018, TOP)
    c.arrow((p[0], p[1] - 0.05), (p[0], f(0, 1.0)[1] + 0.05), color=IN, width=1.2)
    c.arrow(tuple(f(0.004, 1.0)), tuple(f(0.0465, 1.0)), color=IN, width=1.2)
    c.arrow(tuple(f(0.05, 0.94)), tuple(f(0.05, 0.04)), color=IN, width=1.2)
    for n, (x, y) in enumerate(((0.27, 2.19), (0.028, 1.6), (0.009, 0.82), (0.0585, 0.35)), 1):
        q = f(x, y)
        c.circle(tuple(q), 0.19, fill="white", color=IN, width=0.9)
        c.text(tuple(q), str(n), color=IN, size="footnotesize")
    for n, t in enumerate(("find the ceiling: 2.0", "take half of it: 1.0", "go across to the curve", "go down: 0.050 mol/L"), 1):
        y = 4.85 - 0.62 * n
        c.circle((9.55, y), 0.19, fill="white", color=IN, width=0.9)
        c.text((9.55, y), str(n), color=IN, size="footnotesize")
        c.text((9.85, y), STRUT + t, pos="right", gap=0)
    model(c, 13.3, 0.25)
