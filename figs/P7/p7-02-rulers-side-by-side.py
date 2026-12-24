"""P7, Chapter 2, fig:sit-rulers-side-by-side. The same couples on three rulers."""

from _p7 import STRUT, page
from _p7_02 import POTENTIAL

from chb.figlib import FULL, figure

RULERS = (("hydrogen", 0.0), ("silver chloride", 0.210), ("calomel", 0.244))
COUPLES = (("Zn", r"\mathrm{Zn}"), ("Pb", r"\mathrm{Pb}"), ("Cu", r"\mathrm{Cu}"), ("Ag", r"\mathrm{Ag}"))


@figure("p7-02-rulers-side-by-side", size=(FULL, 2.75), kind="graph",
        alt="Three level rulers in volts, one below the other, for hydrogen, silver chloride and calomel. Thin upright lines for zinc, "
            "lead, copper and silver cross all three at the same places. The zero of the second ruler lies 0.210 volts to the right "
            "of the first, and the zero of the third 0.244 volts.")
def rulers(c):
    page(c, FULL, 2.75)
    x0, k = 0.5, 6.7

    def x(v):
        return x0 + k * (v + 0.9)

    for name, label in COUPLES:
        v = POTENTIAL[name]
        c.segment((x(v), 0.75), (x(v), 6.05), color="accent", width=0.9)
        c.label((x(v), 6.05), label, pos="above", color="accent", gap=1)
    for n, (words, zero) in enumerate(RULERS):
        y = 4.75 - 1.85 * n
        c.path([(x(-0.9), y), (x(0.95), y), (x(0.95), y + 0.62), (x(-0.9), y + 0.62)], closed=True, width=0.7, fill="white")
        for m in range(-12, 11):
            v = m / 10 + zero
            if -0.88 < v < 0.93:
                c.segment((x(v), y + 0.62), (x(v), y + (0.42 if m % 2 else 0.32)), width=0.6)
                if m % 2 == 0:
                    c.text((x(v), y + 0.17), f"{m / 10:.1f}".replace("-", "$-$") if m else r"\textbf{0}", size="footnotesize")
        c.path([(x(zero), y + 0.64), (x(zero) - 0.13, y + 0.92), (x(zero) + 0.13, y + 0.92)], closed=True, width=0.6, fill="ink")
        c.text((x(-0.62), y - 0.02), STRUT + "against " + words, pos="below right", gap=2)
