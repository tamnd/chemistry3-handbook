"""P3, Chapter 7, fig:pot-summary-what-pushes. The chemical potential and its four uses."""

import math

from _p3 import page
from _p3_07 import GIBBS, MATTER, STOCK, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-07-summary-what-pushes", size=(FULL, 3.5), kind="drawing",
        alt="In the middle the chemical potential. Around it four panels. A curve of G against the amount with a tangent: read the slope. Two "
            "levels with an arrow down: compare two places. A straight line against the logarithm of the pressure: compute it. Two "
            "stacked arrows for the ratio and the voltage: add a term.")
def summary(c):
    page(c, FULL, 3.5)
    w, h = 5.7, 3.35
    for i, (x, y, title) in enumerate(((0.3, 5.15, "read a slope"), (7.45, 5.15, "compare two places"), (0.3, 0.3, "compute with a logarithm"),
                                       (7.45, 0.3, "add a further term"))):
        c.rounded_rect(x, y, x + w, y + h, 0.12, color=GIBBS, width=0.9, fill="white")
        words(c, (x + w / 2, y + h - 0.35), title)
        a, b = x + 0.75, y + 0.65
        if i != 1:
            c.arrow((a, b), (a, y + h - 0.75), width=0.8)
        if i == 0:
            c.arrow((a, b), (x + w - 0.5, b), width=0.8)

            def g(s):
                return 0.35 + 0.16 * (s - 0.6) ** 2

            c.path([(a + s, b + g(s)) for s in (0.1 * k for k in range(1, 37))], color=GIBBS, width=1.6)
            t, m = 2.4, 0.32 * 1.8
            c.segment((a + t - 1.0, b + g(t) - m), (a + t + 1.2, b + g(t) + 1.2 * m), width=1.0)
            c.point((a + t, b + g(t)), r=2.2)
            c.text((a + 0.1, y + h - 0.95), "$G$", pos="right", size="footnotesize", gap=1)
            c.text((x + w - 0.5, b), "$n_\\mathrm{B}$", pos="below", size="footnotesize", gap=2)
            c.text((a + t + 1.15, b + g(t) + 0.3), "$\\mu_\\mathrm{B}$", pos="right", color=GIBBS, gap=3)
        elif i == 1:
            for x0, y0, t in ((x + 0.5, y + 2.2, "high"), (x + 3.5, y + 0.85, "low")):
                c.segment((x0, y0), (x0 + 1.7, y0), color=GIBBS, width=2.4)
                words(c, (x0 + 0.85, y0 - 0.3), t, size="footnotesize")
            c.arrow((x + 2.35, y + 2.1), (x + 3.4, y + 1.0), color=MATTER, width=1.8)
            words(c, (x + 3.1, y + 1.85), "matter", pos="right", color=MATTER, gap=1)
        elif i == 2:
            c.arrow((a, b), (x + w - 0.5, b), width=0.8)
            c.segment((a, b + 0.15), (a + 3.4, b + 1.55), color=GIBBS, width=1.6)
            c.text((a + 0.1, y + h - 0.95), "$\\mu$", pos="right", size="footnotesize", gap=1)
            c.text((x + w - 0.9, b), "$\\ln p$", pos="below", size="footnotesize", gap=2)
            c.text((a + 2.2, b + 0.5), "slope $RT$", pos="right", color=GIBBS, gap=0)
        else:
            for x0, y0, dy, t, colour in ((a + 0.9, b, 0.95, "$RT\\ln(c_2/c_1)$", GIBBS), (a + 0.9, b + 0.95, 0.75, "$zF\\,\\Delta\\varphi$", STOCK)):
                c.arrow((x0, y0), (x0, y0 + dy), color=colour, width=2.0)
                c.text((x0, y0 + dy / 2), t, pos="right", color=colour, gap=6)
            c.segment((a, b), (a + 1.6, b), width=0.8)
    mx, my = 6.73, 4.4
    for sx, sy in ((-1, 1), (1, 1), (-1, -1), (1, -1)):
        d = math.hypot(1.3, 0.55)
        c.segment((mx + sx * 1.3 / d * 0.4, my + sy * 0.3), (mx + sx * 1.55, my + sy * 0.72), color=GIBBS, width=1.0)
    c.rounded_rect(mx - 0.9, my - 0.4, mx + 0.9, my + 0.4, 0.15, color=GIBBS, width=1.2, fill=tint(GIBBS, 0.8))
    c.text((mx, my), "$\\mu_\\mathrm{B}$")
