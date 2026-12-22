"""P1, Chapter 4, fig:nuc-problem-unknown-spectrum. The mass spectrum of a metal without its name: magnesium, drawn from its
measured masses (ciaaw2026) and shares (iaealivechart2026)."""

from _p1_04 import NEG, under

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

MG = {24: (23.98504, 78.965), 25: (24.98584, 10.011), 26: (25.98259, 11.025)}
assert f"{sum(m * x for m, x in MG.values()) / 100:.2f}" == "24.31"


@figure("p1-04-problem-unknown-spectrum", size=(WIDE, 2.0), aspect="auto", kind="spectrum",
        alt="A mass spectrum with three lines: 79.0 percent at the mass 23.985 u, 10.0 percent at 24.986 u, and 11.0 percent "
            "at 25.983 u.")
def unknown_spectrum(c):
    pl.plot_frame(c, 22.5, 27.5, 0, 98, x="", y="", xticks=(23, 24, 25, 26, 27), yticks=(0, 25, 50, 75))
    for m, x in MG.values():
        c.segment((m, 0), (m, x), color=NEG, width=2.6)
        c.text((m, x), f"{x:.1f}", pos="above", gap=3, color=NEG)
    under(c, 25, 0, "mass of one ion, in u")
    c.text((22.5, 101), "share of the ions, percent", pos="above right", gap=0)
