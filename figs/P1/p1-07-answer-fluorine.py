"""P1, Chapter 7, fig:per-answer-fluorine. The photoelectron spectrum of fluorine, the answer of a problem."""

from _p1_07 import LEVELS, fill, spectrum

from chb.figlib import WIDE, figure


@figure("p1-07-answer-fluorine", size=(WIDE, 2.2), kind="spectrum",
        alt="The spectrum of fluorine: three peaks, 1s at 696.7 eV, 2s at 37.9 eV and 2p at 17.4 eV, with heights as 2 to 2 to 5.")
def answer_fluorine(c):
    assert list(fill(9).values()) == [2, 2, 5] and round(LEVELS["F"]["1s"][0], 1) == 696.7
    spectrum(c, "F", (0, 0, 8.4, 3.6), lo=8, hi=2000, top=7, ticks=(1000, 500, 200, 100, 50, 20, 10), s=0.026)
    c.view(-0.4, 8.8, -1.2, 3.75)
