"""F3, Chapter 7, fig:rep-back-to-u. A flask, a certificate and a table, and the standard uncertainty that each one leads to."""

import math

from _f3_07 import GOOD, MEAN, RANGE, SPREAD, tint

from chb.figlib import FULL, figure

assert round(0.10 / math.sqrt(3), 3) == 0.058 and 0.4 / 2 == 0.2 and abs(0.3 / math.sqrt(9) - 0.1) < 1e-12


@figure("f3-07-back-to-u", size=(FULL, 2.5), aspect="auto", panels=3, cols=3, kind="drawing",
        alt="Three drawings with a result under each. A measuring flask with 100 mL plus-minus 0.10 mL on it, and under it u = a over "
            "root 3 = 0.058 mL. A certificate with 2.4 plus-minus 0.4 milligrams per kilogram and the line k = 2, and under it u = U over 2 = "
            "0.2. A table row with 5.3 plus-minus 0.3 and the line N = 9, and under it u = s over root N = 0.1.")
def back_to_u(cs):
    a, b, d = cs
    # The flask: a round body, a long neck with one ring, a stopper.
    body = [(5 + 1.95 * math.cos(math.radians(t)), 4.55 + 1.75 * math.sin(math.radians(t))) for t in range(107, 434, 6)]
    a.polygon([(4.45, 8.6), *body, (5.55, 8.6)], fill=tint("accent", 0.9), width=0.9)
    a.segment((4.42, 7.6), (5.58, 7.6), color=GOOD, width=1.3)
    a.polygon([(4.55, 8.6), (5.45, 8.6), (5.6, 9.3), (4.4, 9.3)], fill=tint("ink", 0.7), width=0.8)
    a.label((5, 4.95), r"100\ \mathrm{mL}", pos="center", size="footnotesize")
    a.label((5, 4.05), r"\pm\,0.10\ \mathrm{mL}", pos="center", size="footnotesize", color=GOOD)
    # The certificate: a sheet with a head, one result and the line that says what it is.
    b.polygon([(1.5, 2.7), (8.5, 2.7), (8.5, 9.3), (1.5, 9.3)], fill="white", width=0.9)
    b.text((5, 8.6), "certificate", pos="center", size="footnotesize")
    b.segment((2.0, 8.1), (8.0, 8.1), width=0.5)
    b.label((5, 7.0), r"2.4 \pm 0.4\ \mathrm{mg/kg}", pos="center", size="footnotesize", color=RANGE)
    for y in (5.9, 5.4):
        b.segment((2.0, y), (8.0, y), color="muted", width=0.6)
    b.text((5, 4.4), "expanded", pos="center", size="footnotesize", color=RANGE)
    b.label((5, 3.5), "k = 2", pos="center", size="footnotesize", color=RANGE)
    # The table of a paper.
    d.segment((1.0, 8.9), (9.0, 8.9), width=1.1)
    d.text((1.2, 8.2), "mmol/L", pos="right", gap=0, size="footnotesize")
    d.segment((1.0, 7.5), (9.0, 7.5), width=0.6)
    d.text((1.2, 6.5), "glucose", pos="right", gap=0, size="footnotesize")
    d.label((8.8, 6.5), r"5.3 \pm 0.3", pos="left", gap=0, size="footnotesize", color=SPREAD)
    d.segment((1.0, 5.5), (9.0, 5.5), width=1.1)
    d.text((1.2, 4.6), "mean ± standard", pos="right", gap=0, size="footnotesize", color=SPREAD)
    d.text((1.2, 3.7), "deviation,", pos="right", gap=0, size="footnotesize", color=SPREAD)
    d.label((8.8, 3.7), "N = 9", pos="left", gap=0, size="footnotesize", color=SPREAD)
    for c, way in ((a, r"u = a/\sqrt{3} = 0.058"), (b, r"u = U/2 = 0.2"), (d, r"u = s/\sqrt{9} = 0.1")):
        c.arrow((5, 2.35), (5, 1.45), color=MEAN)
        c.label((5, 0.8), way, pos="center", color=MEAN)
