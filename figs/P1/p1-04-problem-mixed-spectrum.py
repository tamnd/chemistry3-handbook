"""P1, Chapter 4, fig:nuc-problem-mixed-spectrum. The spectrum of a mixture of two kinds of molecules: 40 percent Br2 and
60 percent BrCl, computed from the shares of the isotopes."""

from _p1_04 import BR, CL, lines_of, pattern, under

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

MIX = {a: 0.6 * x for a, x in pattern([BR, CL]).items()} | {a: 0.4 * x for a, x in pattern([BR, BR]).items()}
assert [f"{100 * x:.1f}" for x in MIX.values()] == ["23.0", "29.8", "7.2", "10.3", "20.0", "9.7"] and abs(sum(MIX.values()) - 1) < 1e-9


@figure("p1-04-problem-mixed-spectrum", size=(FULL, 2.1), aspect="auto", kind="spectrum",
        alt="A mass spectrum with two groups of three lines. At 114, 116 and 118 the heights are 23.0, 29.8 and 7.2 percent. "
            "At 158, 160 and 162 they are 10.3, 20.0 and 9.7 percent.")
def mixed_spectrum(c):
    pl.plot_frame(c, 108, 168, 0, 37, x="", y="", xticks=(110, 114, 118, 130, 140, 150, 158, 162), yticks=(0, 10, 20, 30))
    lines_of(c, MIX)
    under(c, 138, 0, "mass number of the ion")
    c.text((108, 38), "share of all molecules, percent", pos="above right", gap=0)
