"""P6, Chapter 1, fig:thr-waiting-time. The mean wait until all atoms are in the left half, on an axis with powers of ten."""

from _p6_01 import FACTOR, FULL, log, page, pl, words

from chb.figlib import figure


@figure("p6-01-waiting-time", size=(FULL, 2.8), kind="graph",
        alt="A straight line that rises over the number of atoms from 20 to 100, on an axis with powers of ten. "
            "The wait is 0.1 seconds for 30 atoms, 2 minutes for 40, 1.3 days for 50, almost 4 years for 60 and 4 "
            "million million years for 100.")
def f(c):
    page(c, FULL, 2.8)
    year = 365.25 * 86400


    def wait(n):
        return 2**n / 1e10


    assert round(wait(30), 2) == 0.11 and round(wait(40)) == 110 and round(wait(50) / 86400, 1) == 1.3
    assert round(wait(60) / year, 2) == 3.65 and f"{wait(100) / year:.1e}" == "4.0e+12" and f"{wait(100):.3g}" == "1.27e+20"
    f = pl.Frame(c, (20, 105), (-4, 22), box=(1.7, 1.3, 11.9, 6.2))
    f.axes("", "", xticks=(20, 30, 40, 50, 60, 70, 80, 90, 100), yticks=(-4, 0, 4, 8, 12, 16, 20),
           yticklabels=["10^{-4}", "1", "10^4", "10^8", "10^{12}", "10^{16}", "10^{20}"], over=0.2)
    words(c, 1.7, 6.7, "mean wait / s", pos="right")
    words(c, 6.8, 0.35, "number of atoms")
    f.curve(lambda n: log(wait(n)) / log(10), 20, 103, color=FACTOR)
    for n, s in ((30, "0.1 s"), (40, "2 minutes"), (50, "1.3 days"), (60, "almost 4 years"), (100, "4 million million years")):
        q = f(n, log(wait(n)) / log(10))
        c.point(q, color=FACTOR, r=2.4)
        words(c, *(q + ((0.15, -0.12) if n < 100 else (-0.15, 0.1))), s, pos="right" if n < 100 else "left")
