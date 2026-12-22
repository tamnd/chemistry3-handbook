"""P1, Chapter 7, fig:per-problem-unknown-pes. The spectrum of an element without a name, for a problem: it is sulfur.
The depths are those of the module _p1_07: the X-ray Data Booklet for the inner electrons and NIST for the outer ones."""

from _p1_07 import LEVELS, fill, spectrum

from chb.figlib import WIDE, figure


@figure("p1-07-problem-unknown-pes", size=(WIDE, 2.2), kind="spectrum",
        alt="A spectrum with five peaks and no names. Their depths, from left to right, are about 2500, 230, 160, 20 and 10 eV, and their "
            "heights are as 2 to 2 to 6 to 2 to 4.")
def unknown_pes(c):
    held = fill(16)
    levels = {k: (e[0], held[k]) for k, e in LEVELS["S"].items()}
    assert [n for _, n in levels.values()] == [2, 2, 6, 2, 4]
    spectrum(c, "S", (0, 0, 8.4, 3.6), lo=6, hi=5000, top=7, ticks=(5000, 2000, 1000, 500, 200, 100, 50, 20, 10), s=0.026,
             levels=levels, names=False, numbers=False)
    c.view(-0.4, 8.8, -1.2, 3.75)
