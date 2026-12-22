"""P1, Chapter 7, fig:per-pes-neon. The spectrum of neon: three peaks with two, two and six electrons."""

from _p1_07 import LEVELS, fill, spectrum

from chb.figlib import WIDE, figure


@figure("p1-07-pes-neon", size=(WIDE, 2.35), kind="spectrum",
        alt="The spectrum of neon. Peaks at 870.2 eV and 48.5 eV with an area for two electrons each, and a peak three "
            "times as large at 21.6 eV.")
def pes_neon(c):
    assert [LEVELS["Ne"][k][0] for k in ("1s", "2s", "2p")] == [870.2, 48.47, 21.565] and fill(10)["2p"] == 6
    spectrum(c, "Ne", (0, 0, 8.4, 3.6), lo=8, hi=2000, top=7, ticks=(1000, 500, 200, 100, 50, 20, 10), s=0.026)
    c.view(-0.4, 8.8, -1.35, 4.1)
