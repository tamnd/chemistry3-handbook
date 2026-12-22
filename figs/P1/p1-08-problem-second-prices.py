"""P1, Chapter 8, fig:pul-problem-second-prices. The second ionization energies of nine elements that follow each other in
the table, without their names. NIST Atomic Spectra Database, version 5.12, read on 2026-12-22."""

from _p1_08 import LEFT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SECOND = (75.6401, 18.21115, 25.15483, 24.38314, 29.60125, 35.12112, 34.97081, 40.96297, 47.28636)   # eV, lithium to sodium
assert SECOND[3] < SECOND[2] and SECOND[6] < SECOND[5]


@figure("p1-08-problem-second-prices", size=(FULL, 2.8), kind="graph",
        alt="The price of the second electron of nine elements, called A to I. A costs 75.6 electronvolts. Then the price falls "
            "to 18.2 at B and climbs to 47.3 at I, with a small step down from C to D and a very small one from F to G.")
def second(c):
    f = ph.Frame(c, (0.4, 9.6), (0, 84), box=(0, 0, 10.6, 4.6))
    f.axes("", r"\text{second price}", "", "eV", xticks=range(1, 10), yticks=range(0, 81, 20), grid=False,
           xticklabels=[rf"\text{{{s}}}" for s in "ABCDEFGHI"])
    f.curve((list(range(1, 10)), SECOND), color=LEFT, width=1.1)
    for x, y in enumerate(SECOND, 1):
        c.point(f(x, y), color=LEFT, r=2.4)
        c.label(f(x, y), f"{y:.1f}", pos="right" if x == 1 else "above" if x != 2 else "below", gap=4, size="footnotesize", tick=True)
