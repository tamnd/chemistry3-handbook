"""P3, Chapter 5, fig:low-lab-curve. The curve of the lab on squares of one centimetre, in true size."""

import math

from _p3_05 import ENTROPY, dot, page, ratio, words

from chb.figlib import FULL, figure

POINTS = (5, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 175, 200, 225, 250, 275, 300)


@figure("p3-05-lab-curve-to-cut", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Twelve by eight squares. The curve of heat capacity divided by temperature climbs from zero to 0.79 near 45 K and then falls slowly to 0.49 at 300 K. Nineteen points lie on it.")
def lab(c):
    page(c, FULL, 3.6)
    x0, y0 = 1.05, 1.0

    def at(T, v):
        return x0 + T / 25, y0 + 10 * v

    area = sum(ratio(0.5 * k + 0.25) * 0.5 for k in range(600)) / 2.5
    assert abs(area - 67.4) < 0.1, area
    for k in range(13):
        c.segment((x0 + k, y0), (x0 + k, y0 + 8), color="ink" if k == 0 else "muted", width=1.4 if k == 0 else 0.6)
        words(c, x0 + k, y0 - 0.3, str(25 * k), size="footnotesize")
    for k in range(9):
        c.segment((x0, y0 + k), (x0 + 12, y0 + k), color="ink" if k == 0 else "muted", width=1.4 if k == 0 else 0.6)
        words(c, x0 - 0.12, y0 + k, f"{k / 10:.1f}" if k else "0", pos="left", size="footnotesize")
    c.path([at(T / 2, ratio(T / 2)) for T in range(601)], color=ENTROPY, width=1.6)
    for T in POINTS:
        dot(c, at(T, ratio(T)), ENTROPY, 0.07)
    words(c, x0 + 6, 0.25, "temperature in K")
    c.text((x0 + 11.9, y0 + 7.5), r"$C_{p,\mathrm{m}}/T$ \strut in J/(mol K$^2$)", pos="left", gap=0)
    assert math
